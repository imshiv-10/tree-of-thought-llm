standard_prompt = '''
Please generate the Fibonacci sequence up to the N-th number.
Input: {input}
Output: 
'''

cot_prompt = '''
Please generate the Fibonacci sequence up to the N-th number.
Input: {input}
Let's think step by step.
'''

vote_prompt = '''
Given an instruction and several candidate Fibonacci sequences, which one is correct?
Input: {input}
'''

value_prompt = '''
Check if the following Fibonacci sequence is valid.
Input: {input}
Sequence: {sequence}
Answer (sure/impossible): 
'''
