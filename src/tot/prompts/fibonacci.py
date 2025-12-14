standard_prompt = '''Please calculate the N-th Fibonacci number (starting from 0, 1).
Input: 5
Answer: 5
Input: 0
Answer: 0
Input: 1
Answer: 1
Input: 10
Answer: 55
Input: {input}
Answer:'''

cot_prompt = '''Please calculate the N-th Fibonacci number (starting from 0, 1).
Input: 5
Steps:
F(0) = 0
F(1) = 1
F(2) = F(1) + F(0) = 1 + 0 = 1
F(3) = F(2) + F(1) = 1 + 1 = 2
F(4) = F(3) + F(2) = 2 + 1 = 3
F(5) = F(4) + F(3) = 3 + 2 = 5
Answer: 5
Input: {input}
Steps:
'''
