import socket, unittest
from portscan import scan, parse_ports

class T(unittest.TestCase):
    def test_parse(self): self.assertEqual(parse_ports("22,80-82"), [22, 80, 81, 82])
    def test_finds_open_port(self):
        srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(1)
        port = srv.getsockname()[1]
        try: self.assertIn(port, scan("127.0.0.1", [port, port + 1 if port < 65535 else port - 1]))
        finally: srv.close()

if __name__ == "__main__": unittest.main()
