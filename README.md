# multimodal-annotation-studio

> **Bounding-Box IoU & OCR Word Error Rate Toolkit** — Part of Rayees Yousuf's AI Evaluation, Agentic AI & Software Engineering Portfolio.

[![Category](https://img.shields.io/badge/Category-Data%20Annotation%20and%20Dataset%20Engineering-0EA5E9?style=flat-square)](https://rayeesyousufgenai.github.io/rayees-ai-engineering-portfolio/)
[![Stack](https://img.shields.io/badge/Stack-Python-339933?style=flat-square)](#technology-stack)
[![Tests](https://img.shields.io/badge/Tests-2%2F2%20Passing-10B981?style=flat-square)](#testing)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square)](LICENSE)

## 1. Problem & Relevance
Validates 2D bounding-box invariants (`x2 > x1`, `y2 > y1`), computes Intersection-over-Union (IoU), and measures OCR Word Error Rate (WER).

**Who uses this:** Multimodal annotators and document-AI QA engineers.  
**Target Role Alignment:** `Multimodal AI Evaluator`

## 2. Key Features
- **Zero-Dependency Core:** Runs completely offline without paid API keys or external SaaS dependencies.
- **Deterministic & Reproducible:** Clear pass/fail criteria and structured JSON/dict outputs suitable for CI gates.
- **Automated Verification:** Includes unit/integration tests and GitHub Actions CI (`ci.yml`).
- **Transparent Provenance:** Built for reproducible evaluation and clearly separates synthetic fixtures from human-authored ground truth.

## 3. Architecture
```text
Input / Fixture  ──▶  Core Engine (src/multimodal_studio/__init__.py, src/multimodal_studio/__pycache__/__init__.cpython-313.pyc, src/multimodal_studio/__pycache__/metrics.cpython-313.pyc, src/multimodal_studio/metrics.py)  ──▶  Structured Output (IoU score (0..1) and OCR WER)
                             │
                             ▼
                    Automated Tests (tests/__pycache__/test_multimodal.cpython-313.pyc, tests/test_multimodal.py)
```

## 4. Technology Stack
- **Language / Runtime:** Python (Python 3.10+ Standard Library)
- **Testing:** `unittest` / `pytest`-compatible
- **CI/CD:** GitHub Actions (`.github/workflows/ci.yml`)

## 5. Installation & Quick Start
```bash
git clone https://github.com/RayeesYousufGenAi/multimodal-annotation-studio.git
cd multimodal-annotation-studio
```

### Usage
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
Expected output structure: `IoU score (0..1) and OCR WER`.

## 6. Testing
Run the full automated test suite locally:
```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```
Verified status: **2/2 tests passing** (`0` failures).

## 7. Known Limitations
- Uses deterministic baseline heuristics so benchmarks run offline and reproducibly without paid LLM inference costs.
- Should be paired with domain-expert human review when deploying to high-stakes production workflows.

## 8. Security & Privacy
- Never commit API keys, credentials, or confidential data; see [SECURITY.md](SECURITY.md).
- All included fixtures are synthetic or isolated educational test cases.

## 9. Roadmap
- Add optional live LLM/Ollama adapter alongside the deterministic baseline.
- Expand benchmark fixture coverage and export HTML/Markdown summary reports.

## 10. License & Maintainer
- **License:** [MIT](LICENSE)
- **Maintainer:** **Rayees Yousuf** — [GitHub](https://github.com/RayeesYousufGenAi) • [LinkedIn](https://linkedin.com/in/rayeesyousuf) • [Portfolio](https://rayeesyousuf.is-a.dev)
- *Disclosure:* Engineered with AI-assisted development workflows and verified via automated test execution.
