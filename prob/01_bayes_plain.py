"""
Day 1 - Conditional probability & Bayes, by simulation (plain Python, no numpy).

Problem: a disease affects 1% of people. A test catches 95% of real cases,
but also wrongly flags 5% of healthy people. You test positive.
What is P(disease | positive)?

Write your GUESS before running anything:  guess = ___
P(disease) = 1/100
P(positive) = 95/100
P(disease/positive) = (1/100)*(95/100)
Idea: instead of using a formula, create 100,000 fake people, give each one
the disease (or not) and a test result (or not), then just COUNT.
"""
import random

random.seed(0)          # makes the "random" numbers the same every run
N = 100_000     # number of fake people
disease_rate = 0.001
# ---------------------------------------------------------------
# PART 1 - done for you: decide who is sick
# random.random() gives a number between 0 and 1.
# It is below 0.01 exactly 1% of the time -> that person is sick.
# ---------------------------------------------------------------
sick = []
for i in range(N):
    sick.append(random.random() < disease_rate)

print("fraction sick:", sum(sick) / N)   # True counts as 1, so sum() = number of sick people
# Run the file now. You should see about 0.01. If yes, Part 1 works.

# ---------------------------------------------------------------
# PART 2 - your turn (same pattern as Part 1): give everyone a test result
# Sick person    -> test is positive 95% of the time
# Healthy person -> test is positive  5% of the time
# Replace each `pass` with ONE line copied from Part 1, with the number changed.
# ---------------------------------------------------------------
positive = []
for i in range(N):
    if sick[i]:
        positive.append(random.random() < 0.95)
    else:
        positive.append(random.random() < 0.05)
print("fraction positive:", sum(positive)/N)
# Check: print("fraction positive:", sum(positive) / N)
# Before running, predict this number. (Hint: 1% of people x 95% + 99% of people x 5%)

# ---------------------------------------------------------------
# PART 3 - your turn: among the people who tested positive, what fraction are sick?
# Two counters and one loop:
#   pos_count      = how many people tested positive
#   pos_and_sick   = how many people tested positive AND are sick
# answer = pos_and_sick / pos_count
# ---------------------------------------------------------------
# TODO
pos_sick = []
pos_count = sum(positive)
for i in range(N):
    if sick[i] and positive[i] == True:
        pos_sick.append(1)
print(sum(pos_sick))
answer = sum(pos_sick)/(pos_count)
print(answer*100)
        

# ---------------------------------------------------------------
# PART 4 - only now: write Bayes' theorem on paper with the numbers above
#   P(sick | positive) = P(positive | sick) * P(sick) / P(positive)
# Does it match your simulated answer? Add one line to notes/prob_ideas.md.
# Stretch: change 0.01 to 0.10 and to 0.001 in Part 1. How does the answer move? Why?
# ---------------------------------------------------------------

#P(sick) = 0.01
#P(positive | sick) = 0.95
#P(positive | !sick) = 0.05
#P(sick | positive) = ((0.95)*(0.01))/((0.95*0.01)+(0.99*0.05))
#=15.7375
##Stretch
#answer changes to 67.7449, because more people are affected and the number of people who test positive and sick increase, positive and not sick decreases, due to higher likeliness of disease among population
