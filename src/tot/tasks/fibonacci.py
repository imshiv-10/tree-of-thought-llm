import re
from tot.tasks.base import Task
from tot.prompts.fibonacci import *

class FibonacciTask(Task):
    """
    Input (x)   : an integer N
    Output (y)  : the Fibonacci sequence up to the N-th number
    Reward (r)  : 1 if correct, 0 otherwise
    """
    def __init__(self, n_tasks=10):
        super().__init__()
        self.data = list(range(5, 5 + n_tasks)) # Generates tasks for N=5 to N=14
        self.steps = 1
        self.stops = [None] 

    def __len__(self) -> int:
        return len(self.data)
    
    def get_input(self, idx: int) -> str:
        return str(self.data[idx])
    
    def test_output(self, idx: int, output: str):
        n = self.data[idx]
        expected_sequence = self.get_fibonacci_sequence(n)
        
        # Extract numbers from output
        numbers = [int(x) for x in re.findall(r'\d+', output)]
        
        # Check if the extracted numbers match the expected sequence
        # We look for the sequence in the numbers found
        
        # Simple check: do the found numbers contain the expected sequence?
        # The output might contain the input number N as well.
        
        # Let's try to match exact sequence at the end or somewhere
        
        is_correct = False
        if len(numbers) >= len(expected_sequence):
            # Check if expected_sequence appears as a subsequence
            for i in range(len(numbers) - len(expected_sequence) + 1):
                if numbers[i:i+len(expected_sequence)] == expected_sequence:
                    is_correct = True
                    break
        
        return {'r': 1 if is_correct else 0}

    @staticmethod
    def get_fibonacci_sequence(n):
        if n <= 0: return []
        if n == 1: return [0]
        seq = [0, 1]
        while len(seq) < n:
            seq.append(seq[-1] + seq[-2])
        return seq

    @staticmethod
    def standard_prompt_wrap(x: str, y:str='') -> str:
        return standard_prompt.format(input=x) + y

    @staticmethod
    def cot_prompt_wrap(x: str, y:str='') -> str:
        return cot_prompt.format(input=x) + y

    @staticmethod
    def vote_prompt_wrap(x: str, ys: list) -> str:
        prompt = vote_prompt.format(input=x)
        for i, y in enumerate(ys, 1):
            prompt += f'Choice {i}:\n{y}\n'
        return prompt

    @staticmethod
    def vote_outputs_unwrap(vote_outputs: list, n_candidates: int) -> list:
        vote_results = [0] * n_candidates
        for vote_output in vote_outputs:
            pattern = r".*best choice is .*(\d+).*"
            match = re.match(pattern, vote_output, re.DOTALL)
            if match:
                vote = int(match.groups()[0]) - 1
                if vote in range(n_candidates):
                    vote_results[vote] += 1
        return vote_results

    @staticmethod
    def value_prompt_wrap(x: str, y: str) -> str:
        return value_prompt.format(input=x, sequence=y)

    @staticmethod
    def value_outputs_unwrap(x: str, y: str, value_outputs: list) -> float:
        count = 0
        for output in value_outputs:
            if 'sure' in output.lower():
                count += 1
        return count / len(value_outputs)
