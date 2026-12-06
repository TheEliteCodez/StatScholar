import STCORE as c
BANKS = {'DEFINITIONS': 'STDEF0', 'SAMPLING_DEFINITIONS': 'STDEF1', 'MEASUREMENT_DEFINITIONS': 'STDEF2', 'STUDY_DEFINITIONS': 'STDEF3', 'BIAS_DEFINITIONS': 'STDEF4'}

class Bank:

    def __init__(self, name):
        self.name = name

    def __iter__(self):
        return iter(get_definitions(self.name))

    def __getitem__(self, index):
        return get_definitions(self.name, index)

    def __len__(self):
        return len(get_definitions(self.name))

def get_definitions(name, index=None):
    if name == 'REGRESSION_DEFINITIONS':
        return c.call('STREGD1', 'get_definitions', index)
    return c.call(BANKS[name], 'get', index)
DEFINITIONS = Bank('DEFINITIONS')
SAMPLING_DEFINITIONS = Bank('SAMPLING_DEFINITIONS')
MEASUREMENT_DEFINITIONS = Bank('MEASUREMENT_DEFINITIONS')
STUDY_DEFINITIONS = Bank('STUDY_DEFINITIONS')
BIAS_DEFINITIONS = Bank('BIAS_DEFINITIONS')
