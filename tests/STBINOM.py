import STCORE
from STBHELP import STCORE, binomial_exact_event, binomial_exact_ratio, binomial_shape, math, ncr, usual_counts

def solver_bin_exact():
    return STCORE.call('STBINOM2', 'solver_bin_exact')

def solver_bin_at_most():
    return STCORE.call('STBINOM2', 'solver_bin_at_most')

def solver_bin_less():
    return STCORE.call('STBINOM2', 'solver_bin_less')

def solver_bin_at_least():
    return STCORE.call('STBINOM2', 'solver_bin_at_least')

def solver_bin_more():
    return STCORE.call('STBINOM2', 'solver_bin_more')

def solver_bin_between():
    return STCORE.call('STBINOM2', 'solver_bin_between')

def solver_bin_mean_sd():
    return STCORE.call('STBINOM2', 'solver_bin_mean_sd')

def binomial_session(n=None, exact_p=None, first_action=None):
    return STCORE.call('STBINOM2', 'binomial_session', n, exact_p, first_action)

def binomial_method(n, p, event):
    return STCORE.call('STBINOM2', 'binomial_method', n, p, event)
