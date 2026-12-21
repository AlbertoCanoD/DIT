import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import cv2
import numpy as np

from src.thresholding import otsu


class OtsuTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name) / "two tones.png"
        self.output = Path(tmp.name) / "comparison.png"
        self.image = np.array([[30, 200], [200, 30]], dtype=np.uint8)
        self.assertTrue(cv2.imwrite(str(self.source), self.image))

    def run_cli(self, second, output):
        return subprocess.run(
            [sys.executable, otsu.__file__, "-i1", self.source,
             "-i2", second, "-o", output],
            capture_output=True, text=True, timeout=30,
        )

    def test_two_tones(self):
        threshold, mask = otsu.segment(self.image)
        self.assertEqual(threshold, 30)
        np.testing.assert_array_equal(mask, [[0, 255], [255, 0]])

    def test_missing_second_image(self):
        result = self.run_cli("missing.png", self.output)
        self.assertEqual(result.returncode, 2)
        self.assertIn("Cannot read image: missing.png", result.stderr)
        self.assertFalse(self.output.exists())

    def test_png_export(self):
        result = self.run_cli(self.source, self.output)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIsNotNone(cv2.imread(str(self.output)))

    def test_preserves_input(self):
        original = self.source.read_bytes()
        result = self.run_cli(self.source, self.source)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.source.read_bytes(), original)
