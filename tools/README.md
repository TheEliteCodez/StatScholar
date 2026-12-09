# EvoCtl

Command-line administration for the **TI-84 Evo**: load StatScholar, transfer
variables, capture screenshots, import CSV data, and control the calculator.
Run it on your computer with Python 3.10 or later. Do not transfer `tools/` to
the calculator.

## Install

From the StatScholar repository folder:

```sh
python -m pip install -r tools/requirements.txt
```

On Windows, `py` can be used in place of `python`. On Linux, the account needs
access to the calculator's serial device (commonly the `dialout` group). On
macOS the device normally appears as `/dev/cu.usbmodem*`.

## Load StatScholar

Connect and turn on the calculator, then run:

```sh
python tools/evoctl.py load
```

This keeps the frequently used raw-data, binomial, hypothesis, paired-data, graph and shared helpers
as source in **RAM**, stores the remaining compiled helpers in **Archive**,
transfers **STAT1** to **RAM**, verifies the stored contents, and starts STAT1.
The RAM layout avoids repeated slow Archive-library imports on the tested Evo.
It uses the sources in this checkout;
there is no dependency on local scratch files or prebuilt libraries. Temporary
compiler outputs are removed when the command finishes.

Matching helpers are read back and reused. After battery-related RAM loss,
`load` restores the missing RAM helpers and STAT1. The loader removes a matching
helper's old storage variant when switching between RAM source and Archive
bytecode, so imports resolve to one current copy.
Variables outside the current StatScholar module set are left in place. The
command does not remove obsolete modules from older versions.

For the archived helpers, the compiler version is intentional:
`mpy-cross==1.12` emits MPY5 with cached
lookups and 31-bit small integers, matching the tested Evo build. A newer
compiler may emit an incompatible bytecode format. The transport also supports
the OS 7.0 library wrapper; current physical validation is on Evo OS 7.1.

If auto-detection does not find the calculator, specify its port:

```sh
python tools/evoctl.py --port COM4 load
python tools/evoctl.py --port /dev/ttyACM0 load
```

`--port` is a global option and goes before the command. `EVO_USB_SERIAL` is
also supported. A forwarded serial connection can use `--port tcp:host:port`.

To transfer without launching, use `load --no-run`. To load another checkout,
use `load --source /path/to/StatScholar`. To start the installed program later:

```sh
python tools/evoctl.py run
```

The launch sequence uses the Evo's native Python file manager. It is separate
from transfer verification; seeing a successful transfer does not prove every
StatScholar workflow has been tested on the device.

## Calculator administration

```sh
python tools/evoctl.py info
python tools/evoctl.py status
python tools/evoctl.py files
python tools/evoctl.py files --json
python tools/evoctl.py screenshot calculator.png
python tools/evoctl.py send STAT1.py
python tools/evoctl.py send MODULE.8mp2 --target archive
python tools/evoctl.py get STAT1 --type 15 --output STAT1.8xpy2
python tools/evoctl.py delete MYPROG --type 15
python tools/evoctl.py csv-list observations.csv L1
python tools/evoctl.py csv-matrix matrix.csv A
python tools/evoctl.py keys 0,9,0
python tools/evoctl.py break
python tools/evoctl.py logs evo-logs
```

`send` accepts multiple paths. Python source uses its filename stem as the
calculator name unless `--name` is supplied for one file; source is sent to
RAM. Evo variable files retain their embedded names and use `--target`.
Compiled libraries always go to Archive. Transfers overwrite matching
variables. CSV imports default to RAM and overwrite; use `--no-overwrite` to
request otherwise. Scancodes are the Evo protocol's raw codes; key releases
are explicit (`0`).

If a file operation reports `CALCULATOR_BUSY` while Python is running, use
`python tools/evoctl.py break` first, then repeat the operation. Use `run` to
return to StatScholar afterward. `load` performs its own interruption before
transferring files.

OS transfer, OS extraction from pcapng, reboot, and exiting Press-to-Test are
also exposed. See `python tools/evoctl.py --help` and each command's `--help`.
These commands are inherited capabilities; this tool extraction did not run
an OS update or test every device-control operation.

## Development and provenance

`evoctl.py` supplies the public commands, StatScholar library packaging, and
incremental loading. `evo_usb.py` supplies the Kermit serial/TCP transport,
CBOR and Evo formats, variable operations, and low-level device controls.
Both files can be imported from Python. The older flags on
`python tools/evo_usb.py` remain available for existing integrations.

The transport derives from
[Evo-Programming/evo_usb_py](https://github.com/Evo-Programming/evo_usb_py),
with local serial polling and key-transfer error handling retained. Upstream
reference at extraction: `537b8d9343bc5f61385b3e1d21a53749afb7722b`.
That upstream repository did not provide a license file at this revision;
its code is identified separately from StatScholar's original code. This
attribution does not grant additional rights to upstream material.
MicroPython's compiler is installed as a dependency, not bundled here.

Run host tests without a connected calculator:

```sh
python -B -m unittest discover -s tools/tests
```

Windows COM-port loading, readback, screenshots, and launching are exercised
on the physical Evo. Linux/macOS and OS updates require separate device tests.
