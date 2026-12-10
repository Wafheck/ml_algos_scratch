"""
Day 3 - The six distributions GATE uses, by simulation. Plain Python (random + math only).

GUESSES (write them before running anything):
  1. Flip a fair coin 10 times. Average number of heads?                       guess = ___
  2. Chance of EXACTLY 5 heads in those 10 flips?                               guess = ___
  3. Buses arrive randomly, on average one every 10 minutes. You've already
     waited 10 minutes. On average, how much LONGER will you wait?             guess = ___
  4. For a normal (bell curve) variable, what fraction lands within
     1 standard deviation of the mean?                                          guess = ___

What each distribution models (one line each - this is what GATE questions hinge on):
  Bernoulli(p)    one yes/no trial, P(yes) = p                     e.g. one coin flip
  Binomial(n, p)  number of yeses in n independent Bernoulli trials e.g. heads in 10 flips
  Poisson(rate)   number of random events in a fixed window         e.g. calls per hour
  Exponential     WAITING TIME until the next random event          e.g. minutes until the next bus
  Uniform(a, b)   every value between a and b equally likely        e.g. random.uniform(a, b)
  Normal(mu, s)   the bell curve; sums/averages of many things end up here
"""
import random
import math

random.seed(0)
N = 100_000


def show(values, title):
    """Done for you: prints a sideways text histogram of whole-number values."""
    print("\n" + title)
    counts = {}
    for v in values:
        counts[v] = counts.get(v, 0) + 1
    for v in sorted(counts):
        frac = counts[v] / len(values)
        print(f"{v:>3} | {'#' * int(frac * 200):<60} {frac:.3f}")


# ---------------------------------------------------------------
# PART 1 - done for you: Bernoulli -> Binomial
# One flip = Bernoulli(0.5). Ten flips, count heads = Binomial(10, 0.5).
# ---------------------------------------------------------------
n, p = 10, 0.5
heads = []
for t in range(N):
    h = 0
    for flip in range(n):
        if random.random() < p:
            h += 1
    heads.append(h)

show(heads, "Binomial(10, 0.5): number of heads in 10 flips")
mean_h = sum(heads) / N
var_h = sum((x - mean_h) ** 2 for x in heads) / N
print("simulated mean:", mean_h, "  simulated variance:", var_h)
print("formula   mean: n*p =", n * p, "  formula variance: n*p*(1-p) =", n * p * (1 - p))

# ---------------------------------------------------------------
# PART 2 - your turn: P(exactly 5 heads)
# (a) From the simulation: what fraction of the trials in `heads` equal 5?
# (b) From the formula: C(10, 5) * p^5 * (1-p)^5     -> math.comb(10, 5) gives C(10, 5)
# Print both. Do they match?
# ---------------------------------------------------------------
# TODO


# ---------------------------------------------------------------
# PART 3 - your turn: Exponential waiting times, and "memoryless"
# random.expovariate(rate) gives one waiting time. Average wait = 1/rate.
# Buses every 10 minutes on average -> rate = 0.1
#   (a) make a list `waits` of N waiting times; print their average (should be about 10)
#   (b) keep ONLY the waits longer than 10 (you've already waited 10 minutes)
#       and print the average of (wait - 10) for those = the EXTRA time you wait.
#       Compare with your guess 3.
# ---------------------------------------------------------------
# TODO


# ---------------------------------------------------------------
# PART 4 - your turn: Uniform(a, b)
# random.uniform(2, 8) gives one number between 2 and 8, all equally likely.
# Make N of them; print the simulated mean and variance.
# Formulas to compare: mean = (a+b)/2, variance = (b-a)^2 / 12
# (Same mean/variance code as Part 1 - reuse it.)
# ---------------------------------------------------------------
# TODO


# ---------------------------------------------------------------
# PART 5 - your turn: Normal(0, 1) and the 68-95-99.7 rule
# random.gauss(0, 1) gives one standard normal value (mean 0, standard deviation 1).
# Make N of them. What fraction has abs(value) < 1?  < 2?  < 3?
# ---------------------------------------------------------------
# TODO


# ---------------------------------------------------------------
# STRETCH - Poisson, built from Exponential (they are the same process seen two ways)
# Calls arrive at rate 3 per hour; gaps between calls are expovariate(3).
# For ONE hour: keep adding gaps while the total time is < 1, count the calls.
# Repeat N times -> list `calls`. Then:
#   show(calls, "Poisson(3): calls in one hour")
#   print the simulated mean and variance. What do you notice? (GATE asked this: DA 2024 Q11)
# ---------------------------------------------------------------
# TODO


# ---------------------------------------------------------------
# PART 6 - on paper, then add to notes/prob_ideas.md (only what you used):
#   Distribution     Mean        Variance        Key fact
#   Bernoulli(p)     p           p(1-p)
#   Binomial(n,p)    np          np(1-p)         P(X=k) = C(n,k) p^k (1-p)^(n-k)
#   Poisson(rate)    rate        rate            P(X=k) = e^-rate * rate^k / k!
#   Exponential(r)   1/r         1/r^2           P(X > x) = e^(-r x); memoryless
#   Uniform(a,b)     (a+b)/2     (b-a)^2/12
#   Normal(mu,s)     mu          s^2             68 / 95 / 99.7 within 1 / 2 / 3 s
# ---------------------------------------------------------------
