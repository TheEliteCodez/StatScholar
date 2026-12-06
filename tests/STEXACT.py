import STCORE as c
from STCORE import gcd, ratio, rdiv, to_ratio, compare_exact, event_match

def as_ratio(text):
    return c.call('STFRAC', 'as_ratio', text)

def read_exact(prompt):
    while True:
        try:
            return as_ratio(input(prompt))
        except (ValueError, ZeroDivisionError):
            print('USE NUMBER, A/B OR %')
