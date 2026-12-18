import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import clash_node_check as c

class TestParse(unittest.TestCase):
    def test_block_style(self):
        nodes = c.parse_proxies(
            "proxies:\n  - name: A\n    type: vless\n"
            "    server: example.com\n    port: 443\n")
        self.assertEqual(len(nodes), 1)
        self.assertEqual(nodes[0]["port"], 443)
    def test_inline_style(self):
        nodes = c.parse_proxies(
            "proxies:\n  - {name: B, type: ss, server: jp.example.com, port: 8388}\n")
        self.assertEqual(nodes[0]["name"], "B")
    def test_demo_data(self):
        self.assertEqual(len(c.DEMO_RESULTS), 3)
        self.assertTrue(any(not r["ok"] for r in c.DEMO_RESULTS))

if __name__ == "__main__":
    unittest.main()
