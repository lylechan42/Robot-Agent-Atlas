"""Exact binomial sensitivity check of the published Novares throughput counts.

Source: https://bleu-robotics.com/blog/novares-packing-1-hour-trial#results-of-a-1-hour-trial
Also available as a November 13 report, p. 4. Assumes independent Bernoulli trials
with a constant probability within each run. No independence of real line events
or causal effect of the training changes is claimed. Read counts from the report.
"""
from math import ceil, comb, fsum, log


def cdf(n, k, p):
    return fsum(comb(n, i) * p**i * (1-p)**(n-i) for i in range(k+1))


def invert(n, k, tail):
    lo, hi = 0., 1.
    for _ in range(54):
        m = (lo + hi) / 2
        if cdf(n, k, m) > tail:
            lo = m
        else:
            hi = m
    return (lo+hi)/2


def summarize(metric, successes, n):
    # All reported rows here have both successes and failures.
    assert 0 < successes < n
    lower, upper = invert(n, successes-1, .975), invert(n, successes, .025)
    print(f'{metric}: {successes}/{n} = {100*successes/n:.3f}%, '
          f'two-sided 95% Clopper-Pearson [{100*lower:.3f}%, {100*upper:.3f}%]')


summarize('36 min packed parts', 90, 97)
summarize('65 min grasp attempts', 207, 213)
summarize('65 min packed parts', 206, 207)
summarize('97 min grasp attempts', 252, 258)
summarize('97 min packed parts', 252, 253)
for sides in (1, 2):
    needed = ceil(log(.05 / sides) / log(.99))
    print(f'95% {sides}-sided lower bound at least 99% with zero misses: n >= {needed}')
