standard_prompt = '''Given n, find the n-th Fibonacci number. (F_0 = 0, F_1 = 1)
Input: 5
Answer: 5
Input: 6
Answer: 8
Input: 7
Answer: 13
Input: 8
Answer: 21
Input: 9
Answer: 34
Input: {input}
'''

cot_prompt = '''Given n, find the n-th Fibonacci number. (F_0 = 0, F_1 = 1)
Input: 5
Steps:
F_0 = 0
F_1 = 1
F_2 = 0 + 1 = 1
F_3 = 1 + 1 = 2
F_4 = 1 + 2 = 3
F_5 = 2 + 3 = 5
Answer: 5
Input: 6
Steps:
F_0 = 0
F_1 = 1
F_2 = 0 + 1 = 1
F_3 = 1 + 1 = 2
F_4 = 1 + 2 = 3
F_5 = 2 + 3 = 5
F_6 = 3 + 5 = 8
Answer: 8
Input: {input}
'''

propose_prompt = '''Given the current sequence of Fibonacci numbers, propose the next number.
Input: 0 1 1 2
Possible next steps:
3
Input: 0 1 1 2 3
Possible next steps:
5
Input: {input}
Possible next steps:
'''

value_prompt = '''Evaluate if the given sequence is a valid start of the Fibonacci sequence (sure/likely/impossible).
0 1 1 2 3
sure
0 1 1 2 4
impossible
0 1 2
impossible
0 1 1
sure
{input}
'''
