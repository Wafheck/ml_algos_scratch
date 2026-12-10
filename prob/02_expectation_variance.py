"""
Day 2 - Random variables, expectation (mean), variance - by simulation. Plain Python.

GUESSES (write them before running anything):
  1. Average value of a fair die roll, over many rolls:        guess = (1+2+3+4+5+6)/6
  2. Variance of a die roll (how spread out the rolls are):    guess = 2.92
  3. On average, how many rolls until you get your first 6?    guess = 6

Words:
  - Random variable X  = a number that comes out of a random experiment (here: the die face)
  - E[X] (expectation) = the long-run average of X
  - Var(X) (variance)  = the long-run average of (X - E[X])^2  -> how far X usually is from its average, squared
"""
import random

random.seed(0)
N = 100_000

# ---------------------------------------------------------------
# PART 1 - done for you: E[X] = long-run average of die rolls
# random.randint(1, 6) gives 1, 2, 3, 4, 5 or 6, each equally likely.
# ---------------------------------------------------------------
rolls = []
for i in range(N):
    rolls.append(random.randint(1, 6))

mean = sum(rolls) / N
print("E[X] (simulated):", mean)

# ---------------------------------------------------------------
# PART 2 - your turn: Var(X) = average of (x - mean)^2 over all rolls
# Same shape as Part 1: loop over rolls, build a list (or a running total), divide by N.
# In Python, squaring is  ** 2
# ---------------------------------------------------------------
# TODO
rolls_squared = []
for i in rolls:
  rolls_squared.append(i**2)
squared_mean = sum(rolls_squared) / N
print("E[X^2] (simulated):", squared_mean)
variance = (squared_mean) - (mean**2) 



# ---------------------------------------------------------------
# PART 3 - your turn: a shortcut formula for variance
#   Var(X) = E[X^2] - (E[X])^2
# E[X^2] = average of (x ** 2) over all rolls. Compute it, then the shortcut.
# Does it match Part 2?
# ---------------------------------------------------------------
# TODO
print("Var(X) (simulated): ", variance)


# ---------------------------------------------------------------
# PART 4 - your turn: expected number of rolls until the first 6
# One "trial" = keep rolling until you see a 6, and record how many rolls it took.
# The skeleton for ONE trial is written; repeat it N times and average the counts.
# ---------------------------------------------------------------
counts = []
for t in range(N):
    n_rolls = 0
    while True:
        n_rolls += 1
        if random.randint(1, 6) == 6:
            counts.append(n_rolls)
            break
    # TODO: store n_rolls in counts

# TODO: print the average of counts
count_avg = sum(counts) / N
print("Average rolls for a 6: ", count_avg)


# ---------------------------------------------------------------
# PART 5 - only now: the exact rules (on paper, then compare)
#   E[X]   = sum over values of  x * P(X = x)            -> for a die: (1+2+...+6) * (1/6)
#   Var(X) = E[X^2] - (E[X])^2                          -> E[X^2] = (1+4+9+16+25+36) * (1/6)
#   Rolls until first success with P(success) = p  ->  on average 1/p   (here p = 1/6)
# Add one line per rule to notes/prob_ideas.md - only the ones you actually used above.
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# STRETCH (this IS a GATE question - DA 2024 Q36, 2 marks):
# A fair die is thrown repeatedly. What is the expected number of throws until
# TWO CONSECUTIVE throws are even numbers?   (A) 2  (B) 4  (C) 6  (D) 8
# Guess first. Then copy Part 4 and change the stopping rule:
# keep track of whether the PREVIOUS throw was even; stop when this one AND the previous one are even.
# ---------------------------------------------------------------
