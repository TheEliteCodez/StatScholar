import STCORE as c

def normal_cdf(z):
    return c.call('STCLTM', 'normal_cdf', z)

def normal_sf(z):
    return c.call('STCLTM', 'normal_sf', z)

def normal_interval(low, high):
    return c.call('STCLTM', 'normal_interval', low, high)

def mean_standard_error(sigma, n):
    return c.call('STCLTM', 'mean_standard_error', sigma, n)

def proportion_standard_error(p, n):
    return c.call('STCLTM', 'proportion_standard_error', p, n)

def clt_menu():
    return c.call('STCLTMNU', 'clt_menu')
