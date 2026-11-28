"""核对采集端提供的样本协议。"""
import unittest

from materials import manifest, read


class CaptureTest(unittest.TestCase):
    def test_capture_examples(self):
        events = manifest()
        tensors = {name: read(name) for name in events['tensors']}
        self.assertTrue(sum(c[1] for c in events["cells"]) == events["parents"][0][2])
        self.assertTrue(any(c[-1] == "masked" for c in events["cells"]))
        self.assertEqual(tensors["flux_x"].shape, (len(events["subfaces"]), 2))

    def test_face_capture_layout(self):
        events = manifest()
        self.assertEqual(sum(row[1] for row in events["neighbor_cells"]), events["parents"][1][2])
        c_cells = {row[0] for row in events["cells"]}
        d_cells = {row[0] for row in events["neighbor_cells"]}
        for index, c_cell, d_cell in events["subfaces"]:
            self.assertIn(c_cell, c_cells)
            self.assertIn(d_cell, d_cells)
            self.assertGreaterEqual(index, 0)
            self.assertLess(index, len(events["subfaces"]))
        for _, _, tensor, rows in (row for row in events["events"] if row[0] == "deliver-face"):
            self.assertTrue(all(0 <= i < len(read(tensor)) for i in rows))
