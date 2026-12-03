import threading
import unittest
from http.server import HTTPServer
from urllib.request import urlopen

from portal.app import PortalHandler

BANNER = "Ministry Administrative Services Portal - Release CR-001"


class CR001Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), PortalHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def get(self, path):
        with urlopen(f"http://127.0.0.1:{self.port}{path}", timeout=5) as r:
            return r.status, r.read().decode("utf-8")

    def test_health_preserved(self):
        status, body = self.get("/health")
        self.assertEqual(status, 200)
        self.assertEqual(body, "OK")

    def test_cr001_banner_visible(self):
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn(BANNER, body)
