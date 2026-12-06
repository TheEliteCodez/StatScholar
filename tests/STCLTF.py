import STCORE as c
from STCLTX0 import read_event, design, show

def proportion_fallback(p, n, random, population):
    return c.call('STCLTXP', 'proportion_fallback', p, n, random, population)

def mean_fallback(mean, sigma, n, random, population, normal_known=False):
    follow = c.call('STCLTR', 'mean_fallback', mean, sigma, n, random, population, normal_known)
    if follow and follow[0] == 'EXACT':
        return c.call('STCLTXE', 'solve', *follow[1])

def uniform_cdf(x, a, b, n):
    return c.call('STCLTXE', 'uniform_cdf', x, a, b, n)
