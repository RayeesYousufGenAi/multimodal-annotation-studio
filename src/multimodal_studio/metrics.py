"""Bounding-box IoU, annotation schema validation, and OCR CER/WER metrics."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BBox:
    x1: float
    y1: float
    x2: float
    y2: float
    label: str

    def validate(self) -> None:
        if self.x2 <= self.x1 or self.y2 <= self.y1:
            raise ValueError(f"Invalid bounding box coordinates for {self.label}")


def compute_iou(a: BBox, b: BBox) -> float:
    a.validate()
    b.validate()
    ix1, iy1 = max(a.x1, b.x1), max(a.y1, b.y1)
    ix2, iy2 = min(a.x2, b.x2), min(a.y2, b.y2)
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area_a = (a.x2 - a.x1) * (a.y2 - a.y1)
    area_b = (b.x2 - b.x1) * (b.y2 - b.y1)
    union = area_a + area_b - inter
    return round(inter / union, 4) if union > 0 else 0.0


def _levenshtein(seq_a: list[str], seq_b: list[str]) -> int:
    dp = list(range(len(seq_b) + 1))
    for i, item_a in enumerate(seq_a, start=1):
        prev = dp[0]
        dp[0] = i
        for j, item_b in enumerate(seq_b, start=1):
            cur = dp[j]
            dp[j] = prev if item_a == item_b else 1 + min(prev, dp[j], dp[j - 1])
            prev = cur
    return dp[-1]


def ocr_wer(reference: str, hypothesis: str) -> float:
    ref_words = reference.strip().split()
    if not ref_words:
        raise ValueError("Reference text cannot be empty")
    hyp_words = hypothesis.strip().split()
    return round(_levenshtein(ref_words, hyp_words) / len(ref_words), 4)
