"""Build docs/literature_matrix.csv and docs/references.bib from the research notes.

usage: python scripts/build_lit_artifacts.py "research_notes/<title>" docs
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

FIELD_MAP = {
    "citation": "citation",
    "dataset(s)": "dataset",
    "dataset": "dataset",
    "dataset(s) and n": "dataset",
    "dataset/n": "dataset",
    "domain/modality": "domain",
    "n per class": "n_per_class",
    "task(s)": "task",
    "task": "task",
    "epoch length/overlap": "epoch",
    "epoch length/overlap; preprocessing": "epoch",
    "preprocessing": "preprocessing",
    "preprocessing → n_qubits": "preprocessing",
    "preprocessing → qubits": "preprocessing",
    "classical preprocessing/feature reduction to n_qubits": "preprocessing",
    "features": "features",
    "classifier(s)": "classifier",
    "quantum model": "quantum_model",
    "classical baselines": "classical_baselines",
    "validation scheme": "validation",
    "validation": "validation",
    "validation scheme / subject_independent / metric_level": "validation",
    "subject_independent": "subject_independent",
    "subject_independent / metric_level": "subject_independent",
    "metric_level": "metric_level",
    "reported metrics": "reported_metrics",
    "metrics": "reported_metrics",
    "metrics (table 1)": "reported_metrics",
    "statistical testing": "statistical_testing",
    "fairness assessment": "fairness",
    "leakage notes": "leakage_notes",
    "leakage-risk notes": "leakage_notes",
    "simulator/hardware": "hardware",
    "simulator/hardware and shots": "hardware",
    "tasks": "task",
    "classifiers": "classifier",
    "classifier": "classifier",
    "unit": "epoch",
    "epoch": "epoch",
    "epochs": "epoch",
    "n": "n_per_class",
    "datasets": "dataset",
    "model": "classifier",
    "models": "classifier",
}
INLINE = re.compile(r"\*\*([A-Za-z_()/ \-]{1,40}?):\*\*")
COLUMNS = [
    "family",
    "year",
    "first_author",
    "doi",
    "citation",
    "domain",
    "dataset",
    "n_per_class",
    "task",
    "epoch",
    "preprocessing",
    "features",
    "classifier",
    "quantum_model",
    "classical_baselines",
    "hardware",
    "validation",
    "subject_independent",
    "metric_level",
    "reported_metrics",
    "statistical_testing",
    "fairness",
    "leakage_notes",
    "source_note",
]
FAMILY = {
    "ds004504_classification_studies.md": "classical/DL on ds004504",
    "eeg_dementia_ml_and_pitfalls.md": "classical/DL on other EEG dementia data",
    "qml_health_and_eeg.md": "quantum ML (health/EEG)",
}
BULLET = re.compile(r"^- \*\*(?P<name>[^*]{2,80}?):?\*\*:?\s*(?P<value>.*)$", re.IGNORECASE)
DOI = re.compile(r"\b(10\.\d{4,9}/[^\s\])>,;]+)", re.IGNORECASE)


def clean(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 <\2>", text)  # md links
    text = text.replace("**", "").replace("*", "")
    return re.sub(r"\s+", " ", text).strip()


def parse_records(path: Path) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    field: str | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        m = BULLET.match(raw)
        if m:
            key = FIELD_MAP.get(m["name"].strip().lower())
            if key == "citation":
                if current:
                    records.append(current)
                current = {}
            if current is not None and key:
                # Compact records carry several "**field:** value" pairs on one line.
                parts = INLINE.split(m["value"])
                field = key
                current[key] = (current.get(key, "") + " " + parts[0]).strip()
                for name, value in zip(parts[1::2], parts[2::2], strict=False):
                    sub = FIELD_MAP.get(name.strip().lower())
                    if sub:
                        field = sub
                        current[sub] = (current.get(sub, "") + " " + value).strip()
                    else:
                        current[field] += f" {name}: {value}"
                continue
            field = None
            continue
        if current is None:
            continue
        if raw.startswith("#"):  # a new section closes the record
            records.append(current)
            current, field = None, None
        elif field and raw.startswith((" ", "\t")) and raw.strip():
            current[field] += " " + raw.strip()  # continuation / sub-bullet
        elif not raw.strip():
            field = None
    if current:
        records.append(current)
    return records


def enrich(rec: dict[str, str], note: str) -> dict[str, str]:
    out = {k: clean(v) for k, v in rec.items()}
    cit = out.get("citation", "")
    year = re.search(r"\b(19|20)\d{2}\b", cit)
    doi = DOI.search(cit)
    out["year"] = year.group(0) if year else ""
    out["doi"] = doi.group(1).rstrip(".") if doi else ""
    out["first_author"] = re.split(r"[,(.]", cit, maxsplit=1)[0].strip()
    out["family"] = FAMILY[note]
    out["source_note"] = note
    return out


def extract_bibtex(text: str) -> list[str]:
    entries, i = [], 0
    while (start := text.find("@", i)) != -1:
        m = re.match(r"@(\w+)\s*\{", text[start:])
        if not m or m.group(1).lower() in {"comment", "string", "preamble"}:
            i = start + 1
            continue
        depth, j = 0, start + m.end() - 1
        while j < len(text):
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
            if depth == 0:
                break
        entries.append(text[start:j].strip())
        i = j
    return entries


def bib_key(entry: str) -> str:
    return re.match(r"@\w+\s*\{\s*([^,\s]+)", entry).group(1)


def bib_doi(entry: str) -> str:
    m = re.search(r"\bdoi\s*=\s*[{\"]([^}\"]+)", entry, re.IGNORECASE)
    return m.group(1).strip().lower().removeprefix("https://doi.org/") if m else ""


def main(notes_dir: Path, docs_dir: Path) -> None:
    rows = []
    for note in FAMILY:
        for rec in parse_records(notes_dir / note):
            if rec.get("citation"):
                rows.append(enrich(rec, note))
    seen, unique = set(), []
    for row in rows:  # the same study can appear in two notes
        ident = row["doi"].lower() or row["citation"][:80].lower()
        if ident in seen:
            continue
        seen.add(ident)
        unique.append(row)
    unique.sort(key=lambda r: (r["family"], r["year"], r["first_author"]))
    with (docs_dir / "literature_matrix.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(unique)

    by_doi, by_key, kept, dups = {}, set(), [], 0
    for note in sorted(notes_dir.glob("*.md")):
        for entry in extract_bibtex(note.read_text(encoding="utf-8")):
            if "=" not in entry:
                continue
            key, doi = bib_key(entry), bib_doi(entry)
            if (doi and doi in by_doi) or key in by_key:
                dups += 1
                continue
            if doi:
                by_doi[doi] = key
            by_key.add(key)
            kept.append(entry)
    header = (
        "% Merged from the research notes behind docs/literature_review.md.\n"
        "% Entries flagged 'verify'/'UNVERIFIED' in a note keep that comment.\n\n"
    )
    (docs_dir / "references.bib").write_text(header + "\n\n".join(kept) + "\n", encoding="utf-8")
    print(f"matrix: {len(rows)} records -> {len(unique)} unique studies")
    print(f"bibtex: {len(kept)} entries kept, {dups} duplicates dropped")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
