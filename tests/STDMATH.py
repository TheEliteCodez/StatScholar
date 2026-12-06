import STCORE
RAW_LIMIT = 100

def sub(a, b):
    return STCORE.call('STDATA2', 'sub', a, b)

def read_raw(title='DATA > RAW'):
    return STCORE.call('STZCRIT', 'read_raw', title)

def median_span(values, start, end):
    return STCORE.call('STDATA2', 'median_span', values, start, end)

def quartiles(values):
    return STCORE.call('STDATA2', 'quartiles', values)

def descriptive(values):
    return STCORE.call('STPAIRMD', 'descriptive', values)

def weighted_stats(rows):
    return STCORE.call('STPAIRMD', 'weighted_stats', rows)

def edit_raw(values):
    return STCORE.call('STDMATH1', 'edit_raw', values)

def edit_frequency(rows):
    return STCORE.call('STDMATH1', 'edit_frequency', rows)

def min_exact(a, b):
    return STCORE.call('STDATA2', 'min_exact', a, b)

def max_exact(a, b):
    return STCORE.call('STDATA2', 'max_exact', a, b)

def value_counts(values):
    return STCORE.call('STDMATH1', 'value_counts', values)

def read_frequency_rows():
    return STCORE.call('STDMATH1', 'read_frequency_rows')
