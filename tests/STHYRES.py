import STCORE as c

def inference(ts, alpha, alternative, degrees=None):
    return c.call('STHYINF', 'inference', ts, alpha, alternative, degrees)

def conclusion(setup, reject):
    return c.call('STPAIRUI', 'conclusion', setup, reject)

def drawing(setup, result, critical):
    return c.call('STHYSH', 'drawing', setup, result, critical)

def step(index, setup, result, probability, critical, reject):
    module = ('STHYREQ','STHYREQ','STHYREQ','STHYTS','STHYTS','STHYSH','STHYPVAL','STPAIRUI','STPAIRUI')[index-1]
    return c.call(module, 'step', index, setup, result, probability, critical, reject)
