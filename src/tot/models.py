import os
from typing import Dict, List, Sequence, Tuple

import backoff
import openai

try:
    import google.generativeai as genai
except ImportError:  # pragma: no cover - optional dependency
    genai = None

completion_tokens = prompt_tokens = 0
usage_breakdown = {
    "openai": {"completion_tokens": 0, "prompt_tokens": 0},
    "gemini": {"completion_tokens": 0, "prompt_tokens": 0},
}

api_key = os.getenv("OPENAI_API_KEY", "")
if api_key != "":
    openai.api_key = api_key
else:
    print("Warning: OPENAI_API_KEY is not set")

api_base = os.getenv("OPENAI_API_BASE", "")
if api_base != "":
    print("Warning: OPENAI_API_BASE is set to {}".format(api_base))
    openai.api_base = api_base

gemini_api_key = os.getenv("GEMINI_API_KEY", "")
if gemini_api_key and genai is not None:
    genai.configure(api_key=gemini_api_key)
elif gemini_api_key and genai is None:
    print("Warning: GEMINI_API_KEY is set but google-generativeai is not installed")

_gemini_model_cache: Dict[str, "genai.GenerativeModel"] = {}


@backoff.on_exception(backoff.expo, openai.error.OpenAIError)
def completions_with_backoff(**kwargs):
    return openai.ChatCompletion.create(**kwargs)


@backoff.on_exception(backoff.expo, Exception, max_tries=5)
def _gemini_generate_content(model_name: str, contents: List[Dict], generation_config: Dict):
    if genai is None:
        raise ImportError(
            "google-generativeai is required for Gemini backends. "
            "Install it via `pip install google-generativeai`."
        )
    if not gemini_api_key:
        raise EnvironmentError("GEMINI_API_KEY is not set")
    if model_name not in _gemini_model_cache:
        _gemini_model_cache[model_name] = genai.GenerativeModel(model_name)
    model = _gemini_model_cache[model_name]
    return model.generate_content(
        contents=contents,
        generation_config=generation_config,
        safety_settings=None,
        stream=False,
    )


def _record_usage(provider: str, prompt: int = 0, completion: int = 0):
    global completion_tokens, prompt_tokens
    completion_tokens += completion
    prompt_tokens += prompt
    if provider not in usage_breakdown:
        usage_breakdown[provider] = {"completion_tokens": 0, "prompt_tokens": 0}
    usage_breakdown[provider]["completion_tokens"] += completion
    usage_breakdown[provider]["prompt_tokens"] += prompt


def _is_gemini_backend(model: str) -> bool:
    return (model or "").lower().startswith("gemini")


def gpt(prompt, model="gpt-4", temperature=0.7, max_tokens=1000, n=1, stop=None) -> list:
    messages = [{"role": "user", "content": prompt}]
    return chatgpt(messages, model=model, temperature=temperature, max_tokens=max_tokens, n=n, stop=stop)


def chatgpt(messages, model="gpt-4", temperature=0.7, max_tokens=1000, n=1, stop=None) -> list:
    if _is_gemini_backend(model):
        return _gemini_chat(messages, model=model, temperature=temperature, max_tokens=max_tokens, n=n, stop=stop)
    return _openai_chat(messages, model=model, temperature=temperature, max_tokens=max_tokens, n=n, stop=stop)


def _openai_chat(messages, model="gpt-4", temperature=0.7, max_tokens=1000, n=1, stop=None) -> list:
    outputs = []
    remaining = n
    while remaining > 0:
        cnt = min(remaining, 20)
        remaining -= cnt
        res = completions_with_backoff(
            model=model,
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            n=cnt,
            stop=stop,
        )
        outputs.extend([choice.message.content for choice in res.choices])
        _record_usage(
            "openai",
            prompt=res.usage.prompt_tokens,
            completion=res.usage.completion_tokens,
        )
    return outputs


def _gemini_chat(messages, model="gemini-1.5-pro", temperature=0.7, max_tokens=1024, n=1, stop=None) -> list:
    outputs = []
    remaining = n
    contents = _convert_messages_to_gemini(messages)
    stop_sequences = None
    if stop:
        if isinstance(stop, str):
            stop_sequences = [stop]
        elif isinstance(stop, Sequence):
            stop_sequences = list(stop)
    while remaining > 0:
        cnt = min(remaining, 8)
        remaining -= cnt
        generation_config = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
            "candidate_count": cnt,
        }
        if stop_sequences:
            generation_config["stop_sequences"] = stop_sequences
        res = _gemini_generate_content(model, contents, generation_config)
        outputs.extend(_extract_gemini_candidates(res))
        prompt_tok, completion_tok = _gemini_usage(res)
        _record_usage("gemini", prompt=prompt_tok, completion=completion_tok)
    return outputs


def _convert_messages_to_gemini(messages: List[Dict]) -> List[Dict]:
    role_map = {"user": "user", "assistant": "model", "system": "user"}
    contents = []
    for message in messages:
        role = role_map.get(message.get("role", "user"), "user")
        text = message.get("content", "")
        # Gemini expects at least one non-empty part
        if not isinstance(text, str):
            text = str(text)
        contents.append({"role": role, "parts": [{"text": text}]})
    return contents


def _extract_gemini_candidates(response) -> List[str]:
    candidates = getattr(response, "candidates", None) or []
    outputs = []
    for candidate in candidates:
        content = getattr(candidate, "content", None)
        if not content:
            continue
        parts = getattr(content, "parts", []) or []
        text = "".join(getattr(part, "text", "") or str(part) for part in parts)
        text = text.strip()
        if text:
            outputs.append(text)
    return outputs


def _gemini_usage(response) -> Tuple[int, int]:
    metadata = getattr(response, "usage_metadata", None)
    if not metadata:
        return 0, 0
    prompt_tok = getattr(metadata, "prompt_token_count", 0) or 0
    completion_tok = getattr(metadata, "candidates_token_count", 0) or getattr(metadata, "output_token_count", 0) or 0
    return int(prompt_tok), int(completion_tok)


def gpt_usage(backend="gpt-4"):
    backend = backend or "gpt-4"
    if backend in {"gpt-4", "gpt-3.5-turbo", "gpt-4o"}:
        completion = usage_breakdown["openai"]["completion_tokens"]
        prompt = usage_breakdown["openai"]["prompt_tokens"]
        if completion == prompt == 0:
            cost = 0
        elif backend == "gpt-4":
            cost = completion / 1000 * 0.06 + prompt / 1000 * 0.03
        elif backend == "gpt-3.5-turbo":
            cost = completion / 1000 * 0.002 + prompt / 1000 * 0.0015
        elif backend == "gpt-4o":
            cost = completion / 1000 * 0.00250 + prompt / 1000 * 0.01
    elif _is_gemini_backend(backend):
        completion = usage_breakdown["gemini"]["completion_tokens"]
        prompt = usage_breakdown["gemini"]["prompt_tokens"]
        cost = None  # Pricing varies by tier; surface token counts only.
    else:
        completion = completion_tokens
        prompt = prompt_tokens
        cost = None
    return {
        "completion_tokens": completion,
        "prompt_tokens": prompt,
        "cost": cost,
        "breakdown": usage_breakdown,
    }
