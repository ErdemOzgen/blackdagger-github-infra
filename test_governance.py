from governance import ROOT, verify, json
import unittest
from unittest.mock import patch


class Governance(unittest.TestCase):
    @patch("socket.socket", side_effect=AssertionError)
    def test_G04_C02(self, network):
        rows = json.loads((ROOT / "catalog.json").read_text())
        verify(rows)
        self.assertEqual(len(rows), 30)
        for bad in (
            rows + rows[:1],
            [dict(rows[0], sha256="0" * 64)] + rows[1:],
            [dict(rows[0], state="active")] + rows[1:],
        ):
            with self.assertRaises(ValueError):
                verify(bad)
        network.assert_not_called()
