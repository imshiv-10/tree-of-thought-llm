import re
import os
from tot.tasks.base import Task, DATA_PATH
from tot.prompts.fibonacci import * 

class FibonacciTask(Task):
    """
    Input (x)   : an integer n
    Output (y)  : the n-th fibonacci number
    Reward (r)  : 0 or 1, depending on whether the answer is correct
    """
    def __init__(self, file=''):
        """
        file: placeholder
        """
        super().__init__()
        self.data = [str(i) for i in range(0, 20)] # Test 0 to 19
        self.value_cache = {}
        self.steps = 10 # dummy

    def __len__(self) -> int:
        return len(self.data)
    
    def get_input(self, idx: int) -> str:
        return self.data[idx]

    def test_output(self, idx: int, output: str):
        try:
            # Look for the last number in the output
            lines = output.strip().split('\n')
            last_line = lines[-1]
            if 'answer:' in last_line.lower():
                ans_str = last_line.lower().split('answer:')[-1].strip()
            else:
                ans_str = last_line.strip()
            
            # Simple cleanup
            ans = int(re.search(r'\d+', ans_str).group())
            
            n = int(self.data[idx])
            correct = self.fib(n)
            return {'r': 1 if ans == correct else 0}
        except Exception as e:
            # print(e)
            return {'r': 0}

    def fib(self, n):
        if n <= 0: return 0
        if n == 1: return 1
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
    
    @staticmethod
    def propose_prompt_wrap(x: str, y: str='') -> str:
        return propose_prompt.format(input=x)
    
    @staticmethod
    def value_prompt_wrap(x: str, y: str) -> str:
        return value_prompt.format(input=y)
    
    @staticmethod
    def value_outputs_unwrap(x: str, y: str, value_outputs: list) -> float:
        # crude value extraction
        if 'sure' in value_outputs or 'sure' in str(value_outputs):
            return 1
        if 'likely' in value_outputs:
            return 0.5
        return 0
