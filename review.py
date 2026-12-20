"""Validate a three-file handoff without invoking a model."""
import argparse
import hashlib
import json
from pathlib import Path


def run(folder):
    draft = (folder / "draft.md").read_text(encoding="utf-8-sig")
    review = json.loads((folder / "review.json").read_text(encoding="utf-8-sig"))
    sources = json.loads((folder / "evidence.json").read_text(encoding="utf-8-sig"))
    digest = hashlib.sha256(draft.encode("utf-8")).hexdigest()
    errors = []
    if review.get("draft_sha256") != digest:
        errors.append("Draft changed or hash missing. Review this revision again.")
    author = review.get("author", "").strip().casefold()
    reviewer = review.get("reviewer", "").strip().casefold()
    if not author or not reviewer or author == reviewer:
        errors.append("Assign distinct author and reviewer names.")
    lines = [line.strip() for line in draft.splitlines() if line.strip()]
    claims = review.get("claims", [])
    if not lines or lines != [row.get("text") for row in claims]:
        errors.append("Review every nonblank draft line in order.")
    for n, row in enumerate(claims, 1):
        label = row.get("label")
        source = row.get("source")
        if not source or not sources.get(source, "").strip():
            errors.append(f"Line {n}: missing evidence entry.")
        if label not in {"CONFIRMED", "OBSERVED", "INFERRED"}:
            errors.append(f"Line {n}: invalid evidence label.")
        if label == "INFERRED" and not row.get("risk", "").strip():
            errors.append(f"Line {n}: describe the uncertainty.")
        if row.get("decision") != "reviewed":
            errors.append(f"Line {n}: unresolved review.")
    evidence_hash = hashlib.sha256(json.dumps(sources, sort_keys=True).encode()).hexdigest()
    if evidence_hash != review.get("evidence_sha256"):
        errors.append("Evidence changed or hash missing. Review the sources again.")
    return errors, digest, evidence_hash


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    try:
        errors, draft, evidence = run(parser.parse_args().folder)
    except (OSError, ValueError, AttributeError, TypeError) as exc:
        parser.error(str(exc))
    print("draft_sha256", draft)
    print("evidence_sha256", evidence)
    print("\n".join(errors) if errors else "Checks passed. Human decision pending.")
    raise SystemExit(int(bool(errors)))
