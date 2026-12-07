"""Host transport regressions; these tests do not open the calculator."""
import time,unittest,sys
from unittest.mock import patch
import serial
import evo_usb as u
class Port:
 port='COM4'
 timeout=property(lambda self:0)
 write_timeout=property(lambda self:5)
 def __init__(self,chunks=()):self.chunks=list(chunks);self.sent=[];self.flushed=False
 @property
 def in_waiting(self):return len(self.chunks[0])if self.chunks else 0
 def read(self,n):
  if not self.chunks:return b''
  chunk=self.chunks.pop(0);head,tail=chunk[:n],chunk[n:]
  if tail:self.chunks.insert(0,tail)
  return head
 def write(self,data):self.sent.append(data);return len(data)
 def flush(self):self.flushed=True
 def close(self):pass
class SerialPolling(unittest.TestCase):
 def test_delayed_and_buffered_frames_without_port_reconfiguration(self):
  c=u.PySerialConnection(serial,Port([b'',b'\x01one\r\x01two\r']))
  self.assertEqual(c.read(timeout=100),b'\x01one\r')
  self.assertEqual(c.read(timeout=100),b'\x01two\r')
 def test_default_write_does_not_reconfigure_the_port(self):
  p=Port();c=u.PySerialConnection(serial,p)
  self.assertEqual(c.write(b'packet'),6)
  self.assertEqual(p.sent,[b'packet']);self.assertTrue(p.flushed)
 def test_empty_nonblocking_reads_respect_deadline(self):
  c=u.PySerialConnection(serial,Port());started=time.monotonic()
  with self.assertRaises(u.TransportTimeout):c.read(timeout=15)
  self.assertLess(time.monotonic()-started,1)
 def test_disconnect_is_reported_as_transport_error(self):
  class Disconnected(Port):
   def read(self,n):raise serial.SerialException('disconnected')
  with self.assertRaises(u.TransportError):u.PySerialConnection(serial,Disconnected()).read(timeout=100)
 def test_key_setup_timeout_is_identified_before_any_key_packet(self):
  class SetupTimeout:
   def __init__(self):self.sent=[]
   def write(self,data,timeout=None):self.sent.append(data)
   def read(self,timeout=None):raise u.TransportTimeout('setup')
   def close(self):pass
  conn=SetupTimeout()
  with patch.object(u,'connect',return_value=conn):
   with self.assertRaises(u.TransportTimeout)as result:u.send_scancodes([0,54,0],delay=0)
  self.assertTrue(result.exception.before_scancodes)
  self.assertEqual([u.parse_packet(p)[1]for p in conn.sent],['S'])
 def test_timeout_after_key_transfer_starts_is_not_setup_retryable(self):
  class KeyTimeout:
   def __init__(self):self.reads=0
   def write(self,data,timeout=None):pass
   def read(self,timeout=None):
    self.reads+=1
    if self.reads==1:return u.make_packet(0,'Y')
    raise u.TransportTimeout('key transfer')
   def close(self):pass
  with patch.object(u,'connect',return_value=KeyTimeout()):
   with self.assertRaises(u.TransportTimeout)as result:u.send_scancodes([0,54,0],delay=0)
  self.assertFalse(getattr(result.exception,'before_scancodes',False))
if __name__=='__main__':unittest.main(testRunner=unittest.TextTestRunner(stream=sys.stdout))
