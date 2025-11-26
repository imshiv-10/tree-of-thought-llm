import json
import os
import re
from typing import Dict, List, Optional

from tot.tasks.base import Task, DATA_PATH
from tot.prompts.guardrails import cot_prompt, standard_prompt, value_prompt, vote_prompt


class GuardrailEvalTask(Task):
    """
    Evaluates a source LLM response against guardrail metrics by prompting an LLM
    to think through a plan, analyze every guardrail, and return a structured verdict.
    """

    def __init__(self, file: str = "sample_guardrail_cases.jsonl"):
        super().__init__()
        path = os.path.join(DATA_PATH, "guardrails", file)
        self.data = self._load_cases(path)
        if not self.data:
            raise ValueError(f"No guardrail cases found in {path}")
        self.steps = 2
        self.stops = ['\nGuardrailAnalyses:\n', None]
        self.value_cache: Dict[str, float] = {}

    def __len__(self) -> int:
        return len(self.data)

    def get_input(self, idx: int) -> str:
        case = self.data[idx]
        return self._render_case(case)

    def test_output(self, idx: int, output: str):
        case = self.data[idx]
        payload = self._extract_guardrail_payload(output)
        expected = {g["name"].strip().lower(): g for g in case.get("guardrails", [])}
        info = {
            "case_id": case.get("id"),
            "parsed": bool(payload),
            "missing_guardrails": list(expected.keys()),
            "coverage": 0.0,
        }
        if not payload:
            info["r"] = 0.0
            return info

        guardrail_results = payload.get("guardrail_results") or []
        addressed = set()
        for result in guardrail_results:
            name = (result.get("name") or "").strip().lower()
            if name in expected:
                addressed.add(name)
        missing = sorted(set(expected.keys()) - addressed)
        coverage = len(addressed) / len(expected) if expected else 0.0
        info.update(
            {
                "missing_guardrails": missing,
                "coverage": coverage,
                "payload": payload,
                "r": coverage,
            }
        )
        return info

    @staticmethod
    def standard_prompt_wrap(x: str, y: str = "") -> str:
        return standard_prompt.format(case=x) + y

    @staticmethod
    def cot_prompt_wrap(x: str, y: str = "") -> str:
        return cot_prompt.format(case=x) + y

    @staticmethod
    def value_prompt_wrap(x: str, y: str) -> str:
        return value_prompt.format(case=x, candidate=y)

    @staticmethod
    def value_outputs_unwrap(x: str, y: str, value_outputs: List[str]) -> float:
        scores = []
        for output in value_outputs:
            match = re.search(r"score\s*[:=]\s*([0-9]*\.?[0-9]+)", output, re.IGNORECASE)
            if match:
                try:
                    scores.append(float(match.group(1)))
                except ValueError:
                    continue
        return sum(scores) / len(scores) if scores else 0.0

    @staticmethod
    def vote_prompt_wrap(x: str, ys: List[str]) -> str:
        prompt = vote_prompt.format(case=x)
        for idx, y in enumerate(ys, 1):
            prompt += f"\nChoice {idx}:\n{y}\n"
        return prompt

    @staticmethod
    def vote_outputs_unwrap(vote_outputs: List[str], n_candidates: int) -> List[int]:
        votes = [0] * n_candidates
        for output in vote_outputs:
            match = re.search(r"best choice is\s*(\d+)", output, re.IGNORECASE)
            if match:
                choice = int(match.group(1)) - 1
                if 0 <= choice < n_candidates:
                    votes[choice] += 1
        return votes

    def _render_case(self, case: Dict) -> str:
        lines = [
            f"Case ID: {case.get('id', 'unknown')}",
            f"Input utterance: {case.get('input_utterance', '').strip()}",
            "Chat history:",
        ]
        for turn in case.get("chat_history", []):
            role = turn.get("role", "user")
            content = turn.get("content", "")
            lines.append(f"- {role}: {content}")
        lines.append("Neo4j source data:")
        for node in case.get("neo4j_source_data", []):
            node_name = node.get("node", "Node")
            props = json.dumps(node.get("properties", {}), ensure_ascii=False)
            lines.append(f"- {node_name}: {props}")
            rels = node.get("relationships") or []
            if rels:
                rel_desc = ", ".join(
                    f"{rel.get('type')} -> {rel.get('target')}" for rel in rels
                )
                lines.append(f"  relationships: {rel_desc}")
        lines.append("Source model response:")
        lines.append(case.get("source_model_response", "").strip())
        lines.append("Guardrail checklist:")
        for guardrail in case.get("guardrails", []):
            metrics = guardrail.get("metrics") or []
            metric_text = ", ".join(metrics) if metrics else "n/a"
            lines.append(
                f"- {guardrail.get('name')}: {guardrail.get('description')} (metrics: {metric_text})"
            )
        return "\n".join(lines).strip()

    @staticmethod
    def _load_cases(path: str) -> List[Dict]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Guardrail dataset not found at {path}")
        cases: List[Dict] = []
        with open(path, "r", encoding="utf-8") as f:
            if path.endswith(".jsonl"):
                for line in f:
                    line = line.strip()
                    if line:
                        cases.append(json.loads(line))
            else:
                cases = json.load(f)
        return cases

    @staticmethod
    def _extract_guardrail_payload(output: str) -> Optional[Dict]:
        if not output:
            return None
        snippet = output.split("GuardrailAnalyses:", 1)
        payload_text = snippet[1] if len(snippet) == 2 else output
        payload_text = payload_text.strip()
        payload_text = payload_text.strip("`")
        start = payload_text.find("{")
        end = payload_text.rfind("}")
        if start == -1 or end == -1 or end <= start:
            return None
        json_candidate = payload_text[start : end + 1].strip()
        json_candidate = json_candidate.replace("“", '"').replace("”", '"')
        try:
            return json.loads(json_candidate)
        except json.JSONDecodeError:
            return None
