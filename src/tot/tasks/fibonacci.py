import re
from tot.tasks.base import Task
from tot.prompts.fibonacci import standard_prompt, cot_prompt

class FibonacciTask(Task):
    """
    Input (x)   : an integer N
    Output (y)  : the N-th Fibonacci number
    Reward (r)  : 0 or 1, depending on whether the answer is correct
    """
    def __init__(self, n_max=30):
        super().__init__()
        self.data = [str(i) for i in range(n_max + 1)]

    def __len__(self) -> int:
        return len(self.data)

    def get_input(self, idx: int) -> str:
        return self.data[idx]

    def test_output(self, idx: int, output: str):
        try:
            # Extract the last number from the output
            # Look for "Answer: X" pattern first
            match = re.search(r'Answer:\s*(\d+)', output, re.IGNORECASE)
            if match:
                pred = int(match.group(1))
            else:
                # Fallback: look for the last number in the text
                numbers = re.findall(r'\d+', output)
                if not numbers:
                    return {'r': 0}
                pred = int(numbers[-1])
            
            n = int(self.data[idx])
            
            if pred == self.fib(n):
                return {'r': 1}
            return {'r': 0}
        except Exception:
            return {'r': 0}
            
    def fib(self, n):
        if n <= 1: return n
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b

    @staticmethod
    def standard_prompt_wrap(x: str, y:str='') -> str:
        return standard_prompt.format(input=x) + y

    @staticmethod
    def cot_prompt_wrap(x: str, y:str='') -> str:
        return cot_prompt.format(input=x) + y
