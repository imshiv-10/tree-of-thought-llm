import re
import os
from tot.tasks.base import Task
from tot.prompts.fibonacci import *

class FibonacciTask(Task):
    """
    Input (x)   : An integer N
    Output (y)  : The Fibonacci sequence up to the N-th term.
    Reward (r)  : 1 if the sequence is correct, 0 otherwise.
    """
    def __init__(self):
        super().__init__()
        self.data = list(range(5, 15))
        self.steps = 10 
        self.stops = ['\n']

    def __len__(self) -> int:
        return len(self.data)

    def get_input(self, idx: int) -> str:
        return str(self.data[idx])

    def test_output(self, idx: int, output: str):
        n = self.data[idx]
        correct_seq = self.get_fib_sequence(n)
        
        # Extract numbers from output
        # Filter out the input N if it appears at the start?
        # Just extract all numbers and check if the correct sequence appears as a subsequence
        numbers = [int(x) for x in re.findall(r'\d+', output)]
        
        # Simple check: does the list of numbers equal the correct sequence?
        # Or does the correct sequence appear at the end?
        
        # Let's check strict equality of the last len(correct_seq) numbers
        if len(numbers) >= len(correct_seq):
            # Check if the last len(correct_seq) numbers match
            if numbers[-len(correct_seq):] == correct_seq:
                return {'r': 1}
            # Also check if it's the entire list
            if numbers == correct_seq:
                 return {'r': 1}
                 
        return {'r': 0}

    @staticmethod
    def get_fib_sequence(n):
        seq = [0, 1]
        if n == 0: return [0]
        while len(seq) <= n:
            seq.append(seq[-1] + seq[-2])
        return seq

    @staticmethod
    def standard_prompt_wrap(x: str, y:str='') -> str:
        return standard_prompt.format(input=x) + y

    @staticmethod
    def cot_prompt_wrap(x: str, y:str='') -> str:
        return cot_prompt.format(input=x) + y
    
    @staticmethod
    def propose_prompt_wrap(x: str, y: str='') -> str:
        current_seq = y if y else "0, 1"
        return propose_prompt.format(input=current_seq)
    
    @staticmethod
    def value_prompt_wrap(x: str, y: str) -> str:
        return value_prompt.format(input=y)
    
    @staticmethod
    def value_outputs_unwrap(x: str, y: str, value_outputs: list) -> float:
        value_names = [_.lower() for _ in value_outputs]
        value_map = {'impossible': 0.001, 'sure': 1} 
        # Count votes
        value = sum(value * value_names.count(name) for name, value in value_map.items())
        return value
