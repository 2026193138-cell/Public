import urllib.parse
import urllib.request
import unittest

from src.hash_table import HashTable
from src.horner_hash import render_horner_calculation
from src.linear_probing_hash_table import LinearProbingHashTable
from src.probing_server import _render_chaining, _render_linear_probing
from src.server import create_server


class HornerHashVisualizationTest(unittest.TestCase):
    def test_calculation_shows_each_character_and_final_bucket(self):
        body = render_horner_calculation("aq", 16)

        self.assertIn("<details", body)
        self.assertIn("Horner 哈希计算过程", body)
        self.assertIn("(0 * 31 + 97) % 16 = 1", body)
        self.assertIn("(1 * 31 + 113) % 16 = 0", body)
        self.assertIn("初始值 0，桶数 16，结果 0", body)

    def test_chaining_and_linear_entries_show_calculation(self):
        chaining_table = HashTable()
        linear_table = LinearProbingHashTable()
        for key in ("a", "q"):
            chaining_table.put(key, "value")
            linear_table.put(key, "value")

        chaining_body = _render_chaining(chaining_table)
        linear_body = _render_linear_probing(linear_table)

        self.assertEqual(chaining_body.count("Horner 哈希计算过程"), 2)
        self.assertEqual(linear_body.count("Horner 哈希计算过程"), 2)
        self.assertIn("start bucket 1", linear_body)
        self.assertIn("final stored bucket 2", linear_body)

    def test_shortener_table_entries_show_calculation(self):
        server = create_server(host="127.0.0.1", port=0)
        server.start()
        try:
            data = urllib.parse.urlencode({"url": "https://example.com/a"}).encode()
            request = urllib.request.Request(
                f"http://127.0.0.1:{server.port}/shorten",
                data=data,
            )
            with urllib.request.urlopen(request):
                pass

            with urllib.request.urlopen(
                f"http://127.0.0.1:{server.port}/table"
            ) as response:
                body = response.read().decode("utf-8")

            self.assertEqual(body.count("Horner 哈希计算过程"), 2)
            self.assertIn("初始值 0，桶数 16，结果", body)
        finally:
            server.stop()


if __name__ == "__main__":
    unittest.main()
