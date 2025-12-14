standard_prompt = '''
Generate the Fibonacci sequence up to index {input}.
The sequence starts with 0, 1.
Output format: 0, 1, 1, ...
'''

cot_prompt = '''
Generate the Fibonacci sequence up to index {input}.
The sequence starts with 0, 1.
Let's think step by step.
'''

propose_prompt = '''
Given the current Fibonacci sequence: {input}
Propose the next number in the sequence.
Possible next numbers:
'''

value_prompt = '''
Given the sequence: {input}
Is this a valid prefix of the Fibonacci sequence?
Answer with "sure" if it is correct, "impossible" if it is incorrect.
'''
