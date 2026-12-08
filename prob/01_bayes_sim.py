"""
Day 1 - Conditional probability & Bayes, by simulation.

Problem: a disease affects 1% of people. A test catches 95% of real cases,
but also wrongly flags 5% of healthy people. You test positive.
What is P(disease | positive)?

Step 0: write your GUESS here before running anything:  guess = ___

P(disease) = 1/100
P(positive) = 95/100
P(disease/positive) = (1/100)*(95/100)

Steps (fill in the TODOs - no peeking at a formula until the end):
"""
import numpy as np

rng = np.random.default_rng(0)
N = 100_000

# TODO 1: make a boolean array `sick` of length N, True with probability 0.01
sick = [False]*N
print(type(sick))
# TODO 2: make `positive`:
#   for sick people  -> True with probability 0.95
#   for healthy ones -> True with probability 0.05
#   hint: draw one uniform number per person, compare against a threshold that depends on `sick`

# TODO 3: among people who tested positive, what fraction are sick?
#   estimate = ...

# TODO 4: print your estimate. Then (only now) write Bayes' theorem by hand
#   and check it gives the same number. Add the one-line idea to notes/prob_ideas.md

# Stretch: change prevalence to 10% and 0.1%. How does the answer move? Why?
