# StatScholar - TI-84 Python Statistics Tutor
# Author: Gregory King
# Date: 2026-09-20
# Copyright (c) 2026 Gregory King
# SPDX-License-Identifier: LicenseRef-StatScholar-Free-Use-No-Sale-1.0
#
# License terms: see LICENSE or STAT1.py.

"""Desktop test adapter for the modular runtime; never transfer this file."""
import importlib
from pathlib import Path
MODULE_NAMES = ('STDEFS', 'STBINFO', 'STSAMPLE', 'STFINITE', 'STNDIST', 'STPCT', 'STEXPER', 'STEXPER1', 'STEXPER1', 'STEXPER4', 'STDICE2', 'STVENN', 'STAT1', 'STCORE', 'STDESC', 'STPROB', 'STGDIAG', 'STBINOM', 'STCOUNT', 'STDMATH', 'STDATA', 'STGRAPH', 'STNDIST', 'STCLT', 'STDIST', 'STNDIST', 'STUNIF', 'STTDIST', 'STTDIST', 'STHIST', 'STSTUDY', 'STSTU1', 'STSTU2', 'STCLTXE', 'STBHELP', 'STBEXTRA', 'STBEXTRA', 'STBW2', 'STBW2', 'STEFMT', 'STBHELP', 'STVIN', 'STVMENU', 'STVCP', 'STVDISP', 'STVRES', 'STCIMEAN', 'STEXACT', 'STEVENT', 'STEXPER', 'STPROB3', 'STBINFO2', 'STBINFO5', 'STBINFO7', 'STBINFO9', 'STPROB1', 'STPROB3', 'STPCT', 'STCOUNT4', 'STCOUNT3', 'STCOUNT4', 'STCOUNT6', 'STCOUNT6', 'STNORM4', 'STNORM3', 'STNORM3', 'STNORM4', 'STDMATH1', 'STPAIRMD', 'STVENN2', 'STDATA2', 'STDATA2', 'STBINOM2', 'STBINOM2', 'STDESC1', 'STDESC2', 'STSAMP1', 'STVENN', 'STHIST2', 'STMDICE2', 'STDICE2', 'STSIZE', 'STZCRIT', 'STCLTMI', 'STCLTXE', 'STCLTXE', 'STCLTM', 'STCLTR', 'STTCRIT', 'STCINUM', 'STCIMEAN', 'STCINUM', 'STCIMEAN', 'STCIMOE', 'STCIMEAN', 'STPCT', 'STSAMP1', 'STCLTF', 'STRULE', 'STHYP', 'STHYPR', 'STHYPR', 'STHYME', 'STHYRES', 'STTBALL', 'STBNWK', 'STDWK')
MODULE_NAMES += tuple(p.stem for p in sorted(Path(__file__).resolve().parent.parent.glob('ST*.py')) if p.stem not in MODULE_NAMES)
MODULES = [importlib.import_module(name) for name in dict.fromkeys(MODULE_NAMES) if name != 'STVIN']
MODULE_NAMES = tuple(p.stem for p in sorted(Path(__file__).resolve().parent.parent.glob('ST*.py')))
# Historical API checks are desktop fixtures, not part of the calculator install.
MODULES.append(importlib.import_module('legacy_ci'))
import STCORE
STCORE.release_topics = lambda *args: None
OWNERS = {name: module for module in reversed(MODULES) for name in vars(module)}

class Runtime:
    def owner(self, name):
        if name in OWNERS:
            return OWNERS[name]
        raise AttributeError(name)

    def __getattr__(self, name):
        return getattr(self.owner(name), name)

    def __setattr__(self, name, value):
        setattr(self.owner(name), name, value)

    def __delattr__(self, name):
        delattr(self.owner(name), name)

s = Runtime()
