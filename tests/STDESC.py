import STCORE




def solver_zscore():
    return STCORE.call('STZSCORE', 'solver_zscore')

def solver_outlier():
    return STCORE.call('STDESC1', 'solver_outlier')

def frequency_stats(rows):
    return STCORE.call('STDESC2', 'frequency_stats', rows)

def frequency_session(rows=None):
    return STCORE.call('STDESC2', 'frequency_session', rows)
