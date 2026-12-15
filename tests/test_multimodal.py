import unittest

from multimodal_studio.metrics import BBox, compute_iou, ocr_wer


class TestMultimodalStudio(unittest.TestCase):
    def test_iou_and_ocr_wer(self):
        a = BBox(0, 0, 10, 10, "invoice_total")
        b = BBox(5, 0, 15, 10, "invoice_total")
        self.assertAlmostEqual(compute_iou(a, b), 0.3333, places=4)
        self.assertEqual(ocr_wer("total amount due 120", "total amount due 125"), 0.25)

    def test_invalid_bbox_raises(self):
        with self.assertRaises(ValueError):
            compute_iou(BBox(10, 10, 5, 5, "bad"), BBox(0, 0, 10, 10, "ok"))


if __name__ == "__main__":
    unittest.main()
