# Probability & Statistics - ideas sheet
One line per idea that a question can hinge on. Add a line only after you've used it in a problem.

## Conditional probability & Bayes
- P(A|B) = P(A and B) / P(B) - "given B" means shrink the world to B, then count
- P(pos|sick) is NOT P(pos): a conditional only describes its own group. P(pos) = add up every group: P(pos|sick)P(sick) + P(pos|healthy)P(healthy)
- P(A and B) = P(A|B) * P(B)  (joint). Divide the joint by P(B) to get the conditional (Bayes)
- Bayes shortcut: imagine N runs and COUNT (disease test: 950 real out of 5,900 positives = 16%; three boxes: 18 runs -> 2 of 8 whites from Box-2 = 0.25)
- Mutually exclusive -> P(A and B) = 0. NOT the same as independent (P(A and B) = P(A)P(B)); exclusive events with nonzero probs are dependent

## Counting
- Divisible by 3 <=> digit sum divisible by 3
- "Choose 4 of 5" = "drop 1" - count the complement when it's easier
- Total = (number of valid sets) x (arrangements of each set), e.g. 2 x 4! = 48
- "Ignoring permutations" = order doesn't matter -> the same numbers count once

## Random variables, expectation, variance
- E[X] = sum of x * P(X = x)   (die: 21/6 = 3.5)
- Var(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2   (die: 91/6 - 3.5^2 = 35/12 = 2.92)
- Trials until the first success, success prob p: on average 1/p   (first 6: 6 rolls)

## CDF
- F(x) = P(X <= x). Median = the x where F(x) = 0.5
- Every CDF: between 0 and 1 (can be exactly 0, so NOT "always positive"), non-decreasing, RIGHT-continuous
- Discrete X -> CDF is a staircase: jumps at each possible value (jump size = P(X = value)), so it is NOT left-continuous at the jumps

## Linear transforms
- E[aZ + b] = a*E[Z] + b
- Var(aZ + b) = a^2 * Var(Z) - adding b shifts, doesn't spread; the sign of a disappears when squared
- Trick: write X - E[X] first, then plug in (X = aZ + b -> X - E[X] = aZ)
