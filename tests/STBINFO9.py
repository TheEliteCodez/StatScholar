from STCORE import ratio, compare_exact
from STCORE import radd, rmul, range_relation
from STEFMT import fixed, exact_text

def to_ratio(value):
    return (value, 1) if isinstance(value, int) else value
from STCORE import number
