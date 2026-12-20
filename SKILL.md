---
name: agent-collaboration
description: Prepare or review a source-backed draft using a three-file handoff.
---

1. Researcher: write a JSON map of evidence IDs to excerpts with a source location in evidence.json. Mark missing information as unknown.
2. Author: use one claim per nonblank line in draft.md. Preserve units, dates and uncertainty. Do not invent numbers to fill gaps.
3. Reviewer: inspect a read-only copy of the evidence and draft. Return a separate review.json. Match every line in order and record an evidence ID. Use CONFIRMED for directly sourced facts, OBSERVED for logged results and INFERRED for interpretations. Include a risk for every inference.
4. Return disputed claims for revision. Mark only examined claims as reviewed. Record the two digests from review.py after comparing the files yourself.
5. Run the checker again. Keep the final human decision separate. Never treat this report as authority to publish.
