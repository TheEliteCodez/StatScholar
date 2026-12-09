"""Host regressions for the public tool; no calculator connection required."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import evoctl
import evo_usb as usb


class EvoCtlTests(unittest.TestCase):
    def test_ram_source_replaces_archive_and_is_read_back(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'STCORE.py';path.write_text('x=1\n')
            old={'dispName':'STCORE','type':18,'mem':True}
            ram={'dispName':'STCORE','type':15,'mem':False}
            with patch.object(usb,'_put_request') as delete,patch.object(usb,'send_file') as send, \
                 patch.object(evoctl,'directory',return_value=[ram]), \
                 patch.object(evoctl,'read_variable',return_value=b'container'), \
                 patch.object(evoctl,'source_bytes',return_value=b'x=1\n'):
                evoctl.sync_ram_source(path,[old])
            delete.assert_called_once()
            send.assert_called_once_with(str(path),'STCORE')

    def test_matching_ram_source_is_reused_and_shadow_archive_removed(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'STCORE.py';path.write_text('x=1\n')
            ram={'dispName':'STCORE','type':15,'mem':False}
            old={'dispName':'STCORE','type':18,'mem':True}
            with patch.object(usb,'_put_request') as delete,patch.object(usb,'send_file') as send, \
                 patch.object(evoctl,'read_variable',return_value=b'container') as read, \
                 patch.object(evoctl,'source_bytes',return_value=b'x=1\n'):
                evoctl.sync_ram_source(path,[ram,old])
            send.assert_not_called();delete.assert_called_once();read.assert_called_once_with(ram)

    def test_ram_readback_mismatch_is_reported(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'STCORE.py';path.write_text('x=1\n')
            ram={'dispName':'STCORE','type':15,'mem':False}
            with patch.object(usb,'send_file'),patch.object(evoctl,'directory',return_value=[ram]), \
                 patch.object(evoctl,'read_variable',return_value=b'container'), \
                 patch.object(evoctl,'source_bytes',return_value=b'wrong'):
                with self.assertRaisesRegex(RuntimeError,'Readback mismatch: STCORE'):
                    evoctl.sync_ram_source(path,[])

    def test_library_roundtrip_and_wrapper_conversion_preserve_bytecode(self):
        bytecode = b'M\x05\x05\x1fexample\0\xff'
        container = evoctl.package_library('STTEST', bytecode)
        self.assertIsNotNone(usb.evo_python_module(container))
        self.assertEqual(usb.evo_file_type(container), 18)
        self.assertEqual(usb.evo_checksum(container[:-2]), int.from_bytes(container[-2:], 'big'))
        converted = usb.repackage_python_module(container)
        self.assertEqual(usb.evo_file_type(converted), 15)
        self.assertEqual(usb.cbor_loads(converted[:-2])['data'], usb.cbor_loads(container[:-2])['data'])
        self.assertIn(bytecode, usb.cbor_loads(container[:-2])['data'])

    def test_wrong_bytecode_version_fails_before_transfer(self):
        with self.assertRaisesRegex(ValueError, 'MPY5'):
            evoctl.package_library('STTEST', b'M\x06wrong')

    def test_load_has_repository_default_and_can_skip_launch(self):
        with patch.object(evoctl, 'load_statscholar') as load:
            evoctl.main(['load', '--no-run'])
        load.assert_called_once_with(TOOLS.parent, False)

    def test_explicit_port_and_scancodes(self):
        with patch.dict(evoctl.os.environ, {}, clear=True), patch.object(usb, 'send_scancodes') as send:
            evoctl.main(['--port', 'COM9', 'keys', '0,0x09,0', '--delay', '0'])
            self.assertEqual(evoctl.os.environ['EVO_USB_SERIAL'], 'COM9')
        send.assert_called_once_with([0, 9, 0], delay=0)

    def test_send_source_uses_stem_and_variable_uses_target(self):
        with patch.object(usb, 'send_file') as source, patch.object(usb, 'send_var_file') as variable:
            evoctl.main(['send', 'STAT1.py', 'STCORE.8mp2', '--target', 'archive'])
        source.assert_called_once_with('STAT1.py', 'STAT1')
        variable.assert_called_once_with('STCORE.8mp2', 'archive')

    def test_missing_sources_do_not_connect(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(usb, 'connect') as connect:
            with self.assertRaisesRegex(ValueError, 'STAT1.py'):
                evoctl.load_statscholar(folder)
        connect.assert_not_called()

    def loader_scenario(self, existing=True, bad_readback=False):
        library_data = b'compiled helper'
        helper = {'dispName': 'STTEST', 'type': 18, 'size': 32, 'mem': True}
        launcher = {'dispName': 'STAT1', 'type': 15, 'size': 40, 'mem': False}
        unrelated = {'dispName': 'L1', 'type': 1, 'size': 4, 'mem': False}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'STAT1.py').write_text('print(1)\n')
            (root / 'STTEST.py').write_text('x=1\n')
            def compile_mock(args, check):
                Path(args[args.index('-o') + 1]).write_bytes(b'M\x05test')
            with contextlib.ExitStack() as stack:
                stack.enter_context(patch.object(evoctl.subprocess, 'run', side_effect=compile_mock))
                stack.enter_context(patch.object(evoctl, 'package_library', return_value=b'container'))
                stack.enter_context(patch.object(usb, 'cbor_loads', return_value={'data': library_data}))
                inventories = [[helper, unrelated], [helper, unrelated, launcher]] if existing else [
                    [unrelated], [helper, unrelated], [helper, unrelated, launcher]]
                stack.enter_context(patch.object(evoctl, 'directory', side_effect=inventories))
                stack.enter_context(patch.object(evoctl, 'read_variable', side_effect=[
                    b'wrong' if bad_readback else library_data, b'launcher']))
                stack.enter_context(patch.object(evoctl, 'source_bytes', return_value=b'print(1)\n'))
                stack.enter_context(patch.object(usb, 'send_break'))
                stack.enter_context(patch.object(evoctl.time, 'sleep'))
                send = stack.enter_context(patch.object(usb, 'send_file'))
                transfer = stack.enter_context(patch.object(usb, 'send_var_file'))
                delete = stack.enter_context(patch.object(usb, '_put_request'))
                run = stack.enter_context(patch.object(evoctl, 'run_statscholar'))
                stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
                if bad_readback:
                    with self.assertRaisesRegex(RuntimeError, 'Readback mismatch: STTEST'):
                        evoctl.load_statscholar(root)
                else:
                    evoctl.load_statscholar(root)
            if bad_readback:
                send.assert_not_called()
                run.assert_not_called()
                return
            send.assert_called_once_with(str(root / 'STAT1.py'), 'STAT1')
            if existing:
                transfer.assert_not_called()
            else:
                self.assertEqual(transfer.call_count, 1)
                self.assertEqual(transfer.call_args.args[1], 'archive')
            delete.assert_not_called()
            run.assert_called_once_with()

    def test_loader_reuses_matching_archive_and_restores_missing_launcher(self):
        self.loader_scenario()

    def test_loader_sends_missing_library_and_verifies_it_before_launch(self):
        self.loader_scenario(existing=False)

    def test_loader_does_not_launch_after_library_readback_mismatch(self):
        self.loader_scenario(existing=False, bad_readback=True)

    def test_kermit_binary_roundtrip(self):
        data = bytes(range(256)) + b'\0' * 300 + b'###~~~\r\n'
        self.assertEqual(usb.decode(usb.encode(data)), data)


if __name__ == '__main__':
    unittest.main()
