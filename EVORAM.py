import gc

gc.collect()
free=gc.mem_free()
used=gc.mem_alloc()
print('EVO PYTHON MEMORY - BYTES')
print('FREE: ',free)
print('USED: ',used)
print('TOTAL: ',free+used)
