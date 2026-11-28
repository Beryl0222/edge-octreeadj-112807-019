"""核对采集端提供的样本协议。"""
import unittest

import numpy

from materials import manifest, read


class CaptureTest(unittest.TestCase):
    def test_capture_examples(self):
        events = manifest()
        tensors = {name: read(name) for name in events['tensors']}
        self.assertTrue(sum(c[1] for c in events["cells"]) == events["parents"][0][2])
        self.assertTrue(any(c[-1] == "masked" for c in events["cells"]))
        self.assertTrue(numpy.allclose(tensors["flux_x"].sum(axis=1),0))
