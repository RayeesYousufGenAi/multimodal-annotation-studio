# Interview Preparation — `multimodal-annotation-studio`

- **Category:** Data Annotation and Dataset Engineering
- **Target Role:** Multimodal AI Evaluator
- **Architecture:** 2D bounding-box IoU calculation and Levenshtein OCR WER.
- **Key Design Decision:** Validating x2 > x1 and y2 > y1 invariants before computing union area.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`2/2` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `multimodal-annotation-studio` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
