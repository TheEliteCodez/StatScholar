#!/usr/bin/env python3
"""EvoCtl: TI-84 Evo file transfers, device control, and StatScholar loading."""
import argparse
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import time

import evo_usb as usb

ROOT = Path(__file__).resolve().parents[1]
RAM_MODULES = frozenset('''STCORE STHYFLOW STHYME STHYPR STHTIN STMEANIN
STVMENU STVDISP STCIWK STHYINF STTCRIT STTBETA STCLTM STZINV STHYSH STHYREQ
STHYTS STHYPVAL STPAIRUI STHYP STHTRUN STHTPLOT STHTHEAD STHTAR STHTAX STGKEY
STGINK STGCHAR STGLYPH STGTAG STANOVA STANOVM STGANOV STPAIRIP STPAIRMD STREGIN
STPRSUM STPMATH STFRAC STEFMT STAFMT STGINTR STDSUM STDSRES
STBEXTRA STBW2 STBWEVT STBHELP STCOMB STBINFO STBNWK STWNUM STGLINES
STBINFO2 STBINFO5 STBINFO7 STDATA2 STDDESC STVRES'''.split())


def package_library(name, bytecode):
    """Wrap MPY5 bytecode in the Evo OS 7.1 library container."""
    if bytecode[:2] != b'M\x05':
        raise ValueError('Evo requires MPY5 bytecode; install mpy-cross==1.12')
    def section(kind, data):
        return len(data).to_bytes(3, 'little') + bytes([kind]) + data + b'\0'
    records = section(0, name.encode('ascii')) + section(2, bytecode)
    payload = b'\x13\x02\xd8\x20' + struct.pack('<I', 8 + len(records)) + records
    body = b'\xbf' + usb.cbor_text('metaData') + b'\xbf'
    for key, value in [('type', 18), ('version', 1), ('flags', 1)]:
        body += usb.cbor_text(key) + usb.cbor_uint(value)
    body += usb.cbor_text('name') + usb.cbor_bytes(usb.token_encode_name(name) + b'\0\0') + b'\xff'
    body += usb.cbor_text('version') + usb.cbor_uint(1)
    body += usb.cbor_text('size') + usb.cbor_uint(len(payload))
    body += usb.cbor_text('data') + usb.cbor_bytes(payload) + b'\xff'
    return body + usb.evo_checksum(body).to_bytes(2, 'big')


def directory():
    return usb.cbor_loads(usb._get_request(
        'hh01/get/hh01/inf/res?name=directory&gotohome=1'))['data']


def directory_when_idle():
    for attempt in range(12):
        try:
            return directory()
        except RuntimeError as error:
            if 'CALCULATOR_BUSY' not in str(error) or attempt == 11:
                raise
            time.sleep(.3)


def read_variable(item):
    return usb.cbor_loads(usb._get_request(
        'hh01/get/hh01/xfr/' + usb.variable_resource_name(item)))['data']


def source_bytes(data):
    k = data[8]
    size = int.from_bytes(data[13 + k:15 + k], 'little')
    return bytes(data[17 + k:17 + k + size])


def run_statscholar():
    """Select STAT1 in the native Python file manager and run it."""
    usb.send_break()
    time.sleep(.7)
    rows = directory_when_idle()
    scripts = sorted(usb.directory_display_name(x) for x in rows
                     if x['type'] == 15 and not x.get('mem')
                     and usb.directory_display_name(x).startswith('S'))
    offset = scripts.index('STAT1')
    usb.send_scancodes([0, 31, 0])
    time.sleep(1)
    usb.send_scancodes([0, 26, 0])
    time.sleep(2)
    usb.send_scancodes([0, 43, 0])
    time.sleep(.5)
    if offset:
        usb.send_scancodes([v for _ in range(offset) for v in (0, 1, 0)])
    usb.send_scancodes([0, 53, 0])
    print('Started STAT1 on the calculator.')


def load_statscholar(root=ROOT, run=True):
    """Sync frequently used source helpers in RAM and other helpers in Archive."""
    import mpy_cross
    root = Path(root)
    entry = root / 'STAT1.py'
    if not entry.is_file():
        raise ValueError('STAT1.py not found in ' + str(root))
    sources = sorted(p for p in root.glob('ST*.py') if p != entry)
    if not sources:
        raise ValueError('StatScholar helper sources not found in ' + str(root))
    names = {p.stem for p in sources}
    if not all(usb.is_valid_evo_python_name(n) for n in names):
        raise ValueError('Python module names must fit the Evo 8-character limit')
    transferred = []
    with tempfile.TemporaryDirectory(prefix='evoctl-') as folder:
        build = Path(folder)
        libraries = {}
        print('Building', len(sources), 'archived helpers...', flush=True)
        for source in sources:
            mpy = build / (source.stem + '.mpy')
            subprocess.run([mpy_cross.mpy_cross, '-msmall-int-bits=31',
                            '-mcache-lookup-bc', '-s', source.name,
                            '-o', str(mpy), str(source)], check=True)
            path = build / (source.stem + '.8mp2')
            path.write_bytes(package_library(source.stem, mpy.read_bytes()))
            libraries[source.stem] = path
        usb.send_break()
        time.sleep(.7)
        before = directory_when_idle()
        def unrelated(rows):
            return sorted((usb.directory_display_name(x), x['type'], x.get('size'), bool(x.get('mem')))
                          for x in rows if not (x['type'] in (15, 18)
                          and usb.directory_display_name(x) in names | {'STAT1'}))
        items = {}
        for item in before:
            name = usb.directory_display_name(item)
            if name in names and item['type'] in (15, 18):
                items.setdefault(name, []).append(item)
        for index, (name, path) in enumerate(sorted(libraries.items()), 1):
            if name in RAM_MODULES:
                sync_ram_source(root / (name + '.py'), items.get(name, []))
                if index % 20 == 0 or index == len(libraries):
                    print('Verified helpers:', index, '/', len(libraries), flush=True)
                continue
            expected = usb.cbor_loads(path.read_bytes()[:-2])['data']
            candidates = items.get(name, [])
            matching = [i for i in candidates if i.get('mem') and read_variable(i) == expected]
            if not matching:
                # Remove a source version that would shadow its compiled library.
                for item in candidates:
                    usb._put_request('hh01/del/' + usb.variable_resource_name(item), b'\x00')
                usb.send_var_file(str(path), 'archive')
                candidates = [i for i in directory() if i['type'] in (15, 18)
                              and usb.directory_display_name(i) == name]
                if not any(i.get('mem') and read_variable(i) == expected for i in candidates):
                    raise RuntimeError('Readback mismatch: ' + name)
                transferred.append(name)
            else:
                for item in candidates:
                    if item is not matching[0]:
                        usb._put_request('hh01/del/' + usb.variable_resource_name(item), b'\x00')
            if index % 20 == 0 or index == len(libraries):
                print('Verified helpers:', index, '/', len(libraries), flush=True)
        usb.send_file(str(entry), 'STAT1')
        after = directory()
        launcher = next(i for i in after if i['type'] == 15
                        and usb.directory_display_name(i) == 'STAT1' and not i.get('mem'))
        if source_bytes(read_variable(launcher)) != entry.read_text().encode():
            raise RuntimeError('Readback mismatch: STAT1')
        if unrelated(before) != unrelated(after):
            raise RuntimeError('Unrelated calculator inventory changed during transfer')
    ram_count = len(names & RAM_MODULES)
    print('StatScholar loaded: STAT1 +', ram_count, 'source helpers in RAM +',
          len(sources)-ram_count, 'Archive helpers; contents verified.', flush=True)
    if run:
        run_statscholar()


def sync_ram_source(path, candidates):
    """Replace an archived helper with the same named RAM source and verify it."""
    name = path.stem
    expected = path.read_text(encoding='utf-8').encode('utf-8')
    matching = [i for i in candidates if i['type'] == 15 and not i.get('mem')
                and source_bytes(read_variable(i)) == expected]
    if not matching:
        for item in candidates:
            usb._put_request('hh01/del/' + usb.variable_resource_name(item), b'\x00')
        usb.send_file(str(path), name)
        actual = next(i for i in directory() if i['type'] == 15 and not i.get('mem')
                      and usb.directory_display_name(i) == name)
        if source_bytes(read_variable(actual)) != expected:
            raise RuntimeError('Readback mismatch: ' + name)
    else:
        for item in candidates:
            if item is not matching[0]:
                usb._put_request('hh01/del/' + usb.variable_resource_name(item), b'\x00')


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--port', help='Serial port or tcp:host:port; default: auto-detect / EVO_USB_SERIAL')
    sub = p.add_subparsers(dest='command', required=True)
    load = sub.add_parser('load', help='Load and start StatScholar from this checkout')
    load.add_argument('--source', type=Path, default=ROOT, help='Folder containing STAT1.py and ST*.py')
    load.add_argument('--no-run', action='store_true', help='Transfer and verify without starting STAT1')
    sub.add_parser('run', help='Start installed StatScholar')
    ls = sub.add_parser('files', help='List calculator variables')
    ls.add_argument('--json', action='store_true')
    sub.add_parser('info', help='Show calculator information')
    sub.add_parser('status', help='Show dynamic calculator information')
    shot = sub.add_parser('screenshot', help='Save the calculator display as PNG')
    shot.add_argument('output', nargs='?', default='screenshot.png')
    shot.add_argument('--mode', type=int, choices=[0, 1, 2], default=0)
    send = sub.add_parser('send', help='Send Python source or an Evo variable file')
    send.add_argument('paths', nargs='+', type=Path)
    send.add_argument('--name', help='Calculator name for one Python source file')
    send.add_argument('--target', choices=['auto', 'ram', 'archive'], default='auto')
    for command in ('get', 'delete'):
        cmd = sub.add_parser(command, help=('Download' if command == 'get' else 'Delete') + ' a calculator variable')
        cmd.add_argument('name')
        cmd.add_argument('--type', type=lambda value: int(value, 0))
        if command == 'get':
            cmd.add_argument('--output')
    for command in ('list', 'matrix'):
        cmd = sub.add_parser('csv-' + command, help='Import a CSV ' + command)
        cmd.add_argument('path')
        cmd.add_argument('name')
        cmd.add_argument('--target', choices=['ram', 'archive'], default='ram')
        cmd.add_argument('--no-overwrite', action='store_true')
    key = sub.add_parser('keys', help='Send decimal or hex scancodes, separated by spaces or commas')
    key.add_argument('scancodes', nargs='+')
    key.add_argument('--delay', type=float, default=.08)
    for command, help_text in [('break', 'Interrupt calculator Python'), ('reboot', 'Reboot the calculator'),
                               ('exit-ptt', 'Exit Press-to-Test mode')]:
        sub.add_parser(command, help=help_text)
    logs = sub.add_parser('logs', help='Download calculator logs')
    logs.add_argument('output', nargs='?', default='evo-logs')
    os_cmd = sub.add_parser('send-os', help='Send an Evo OS bundle')
    os_cmd.add_argument('path')
    extract = sub.add_parser('extract-os', help='Extract an OS image from a pcapng capture')
    extract.add_argument('path')
    extract.add_argument('--output')
    return p


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    if args.port:
        os.environ['EVO_USB_SERIAL'] = args.port
    command = args.command
    if command == 'load':
        load_statscholar(args.source, not args.no_run)
    elif command == 'run':
        run_statscholar()
    elif command == 'files':
        rows = usb.list_files()
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            for row in rows:
                print(f"{row['name']:20s} type={row['type']:2d} {row['size']:8d}B  "
                      + ('Archive' if row['mem'] else 'RAM'))
    elif command in ('info', 'status'):
        print(json.dumps((usb.get_device_info if command == 'info' else usb.get_dynamic_info)(), indent=2))
    elif command == 'screenshot':
        usb.take_screenshot(args.output, args.mode)
    elif command == 'send':
        if args.name and (len(args.paths) != 1 or args.paths[0].suffix.lower() != '.py'):
            p.error('--name requires exactly one .py file')
        for path in args.paths:
            if path.suffix.lower() == '.py':
                name = args.name or path.stem
                if not usb.is_valid_evo_python_name(name):
                    p.error('Python names must contain 1-8 letters/digits/theta')
                usb.send_file(str(path), name)
            else:
                usb.send_var_file(str(path), args.target)
    elif command == 'get':
        usb.get_variable(args.name, args.type, args.output)
    elif command == 'delete':
        usb.delete_variable(args.name, args.type)
    elif command.startswith('csv-'):
        function = usb.send_csv_list if command == 'csv-list' else usb.send_csv_matrix
        function(args.path, args.name, args.target, 'no-overwrite' if args.no_overwrite else 'overwrite')
    elif command == 'keys':
        usb.send_scancodes(usb.parse_scancode_args(args.scancodes), delay=args.delay)
    elif command == 'logs':
        usb.get_logs(args.output)
    elif command == 'send-os':
        usb.send_os(args.path)
    elif command == 'extract-os':
        usb.extract_os_from_pcapng(args.path, args.output)
    else:
        {'break': usb.send_break, 'reboot': usb.reboot, 'exit-ptt': usb.exit_ptt}[command]()


if __name__ == '__main__':
    try:
        main()
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError, ImportError) as error:
        sys.exit('EvoCtl: ' + str(error))
