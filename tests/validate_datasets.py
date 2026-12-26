"""Offline release checks for the 2026-12-26 benchmark. Python 3.9+."""
import csv
import hashlib
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
_SOURCE_ENV = os.environ.get("TAKEAICOURSE_CURRICULUM_JSON", "").strip()
SOURCE = Path(_SOURCE_ENV) if _SOURCE_ENV else None
DATE = "2026-12-26"
VERSION = DATE.replace("-", ".")
SITE = "https://takeaicourse.com"
HOME = SITE + "/datasets"
REPO = "applied-ai-curriculum-benchmarks"
CUR = "applied-ai-curriculum-2027"
FEE = "ai-training-tuition-benchmark-2027"
TASK = "llm-workplace-routing-rubric-2027"
COLUMNS = {
    CUR: """global_week week_label module_code module_month module_title trimester
        week_in_module unit_type week_title estimated_hours video_count
        total_video_duration_seconds is_public_preview module_hours module_core_competency
        unlock_gate_title portfolio_artifact_title portfolio_artifact_format min_dwell_days
        passing_score requires_human_review""".split(),
    FEE: """provider_id provider_name category snapshot_date billing_model auto_renews
        price_usd_low price_usd_high price_display pricing_cadence typical_duration_weeks
        estimated_hours verification_method credential_type us_employer_reimbursement_note
        primary_source_url notes""".split(),
    TASK: """task_id task_name department routing_class recommended_tier primary_failure_mode
        verification_check human_approval_required privacy_sensitivity module_code""".split()
}
MODULES = {f"M-{i:02}" for i in range(1, 7)}
ROUTES = ["deterministic_code", "hybrid_llm_with_deterministic_checks",
          "llm_assisted_human_verified"]


def field_type(key):
    if key in ("is_public_preview", "requires_human_review", "human_approval_required", "auto_renews"):
        return "boolean"
    if key in ("global_week", "module_month", "week_in_module", "estimated_hours",
               "video_count", "total_video_duration_seconds", "module_hours",
               "min_dwell_days", "passing_score", "price_usd_low", "price_usd_high"):
        return "integer"
    return "date" if key == "snapshot_date" else "string"


def read_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def source_rows(source):
    for m in source["modules"]:
        for w in m["weeklyUnits"]:
            videos = w["videos"]
            values = (w["globalWeek"], w["label"], m["code"], m["month"], m["title"],
                      m["trimester"], w["week"], w["type"], w["title"], w["estimatedHours"],
                      len(videos), sum(v["durationSeconds"] for v in videos), w["isPublicPreview"],
                      m["hours"], m["coreCompetency"], m["unlockGate"]["title"],
                      m["portfolioArtifact"]["title"], m["portfolioArtifact"]["format"],
                      m["minDwellDays"], m["passingScore"], m["requiresHumanReview"])
            yield dict(zip(COLUMNS[CUR], values))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_package():
    package = read_json(ROOT / "datapackage.json")
    require(package["profile"] == "data-package" and package["version"] == VERSION
            and package["created"] == DATE and package["homepage"] == HOME
            and package["licenses"][0]["name"] == "CC-BY-4.0", "Package metadata")
    expected = {f"data/{key}.{ext}" for key in COLUMNS for ext in ("csv", "json")}
    resources = package["resources"]
    require(len(resources) == len(expected) and {r["path"] for r in resources} == expected
            and len({r["name"] for r in resources}) == 6, "Resource inventory")
    for item in resources:
        path = ROOT / item["path"]
        content = path.read_bytes()
        require(item["bytes"] == len(content), f"{path.name} byte size")
        require(item["hash"] == "sha256:" + hashlib.sha256(content).hexdigest(),
                f"{path.name} checksum")
        require(item["format"] == path.suffix[1:], f"{path.name} format")
        if path.suffix == ".csv":
            fields = item["schema"]["fields"]
            require(item["profile"] == "tabular-data-resource"
                    and [f["name"] for f in fields] == COLUMNS[path.stem]
                    and all(f["type"] == field_type(f["name"]) and f["description"].strip()
                            for f in fields), f"{path.name} schema")


def check_pair(key, count):
    data = read_json(ROOT / "data" / (key + ".json"))
    require(data["dataset"] == key and data["version"] == VERSION
            and data["updated_at"] == DATE and data["license"] == "CC-BY-4.0"
            and data["publisher"] == "TakeAICourse (CodeAustral LLC)"
            and data["source_url"].startswith(SITE + "/"), f"{key} metadata")
    records = data["records"]
    with (ROOT / "data" / (key + ".csv")).open(encoding="utf8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == COLUMNS[key], f"{key} header")
        rows = list(reader)
    require(len(records) == len(rows) == count, f"{key} row count")
    types = {"integer": int, "boolean": bool, "date": str, "string": str}
    for index, (row, record) in enumerate(zip(rows, records), 1):
        where = f"{key} row {index}"
        require(row.keys() == record.keys() == set(COLUMNS[key]), where + " fields")
        for field, value in record.items():
            if value is None and key == FEE and field == "estimated_hours":
                expected = ""
            else:
                require(type(value) is types[field_type(field)] and str(value).strip(),
                        f"{where} {field} type or missing value")
                expected = str(value).lower() if type(value) is bool else str(value)
            require(row[field] == expected, f"{where} {field} parity")
    return data


def curriculum():
    data = check_pair(CUR, 24)
    rows = data["records"]
    for i, row in enumerate(rows, 1):
        month = (i - 1) // 4 + 1
        require(row["global_week"] == i and row["week_label"] == f"W{i:02}"
                and row["module_code"] == f"M-{month:02}" and row["module_month"] == month
                and row["week_in_module"] == (i - 1) % 4 + 1, f"Week {i} sequence")
    for field, total in (("estimated_hours", 150), ("video_count", 63),
                         ("total_video_duration_seconds", 8437)):
        require(sum(row[field] for row in rows) == total, f"Total {field}")
    expected = dict(total_months=6, total_modules=6, total_weeks=24, total_hours=150,
                    total_videos=63, total_video_duration_seconds=8437, tuition_usd_single=190,
                    tuition_eur_single=190, access_window_months=12, refund_guarantee_days=14,
                    credential_nature="Private continuing education (non-accredited, SHA-256 project-verified)")
    require(data["summary"] == expected, "Curriculum summary")
    if SOURCE is not None and SOURCE.exists():
        original = list(source_rows(read_json(SOURCE)))
        require(len(original) == len(rows), "Source week count")
        for actual, source in zip(rows, original):
            for key, value in source.items():
                require(actual[key] == value, f"Source drift {actual['week_label']} {key}")
        return "24/24 weeks match source (21 fields each)"
    return "24 weeks, 150 hours, 63 videos (set TAKEAICOURSE_CURRICULUM_JSON to cross-check source)"


def tuition():
    data = check_pair(FEE, 7)
    rows = data["records"]
    by_id = {r["provider_id"]: r for r in rows}
    require(len(by_id) == 7 and data["methodology_note"].strip(), "Tuition identifiers or methodology")
    for row in rows:
        url = urlsplit(row["primary_source_url"])
        require(url.scheme == "https" and url.hostname and "." in url.hostname
                and not re.search(r"\s", url.geturl()) and row["snapshot_date"] == DATE
                and 0 <= row["price_usd_low"] <= row["price_usd_high"], row["provider_id"])
    own = by_id["takeaicourse"]
    require(own["price_usd_low"] == own["price_usd_high"] == 190 and not own["auto_renews"]
            and own["billing_model"] == "finite" and own["estimated_hours"] == 150
            and own["primary_source_url"] == SITE + "/enroll", "TakeAICourse terms")


def routing():
    rows = check_pair(TASK, 16)["records"]
    require({r["module_code"] for r in rows} == MODULES
            and {r["routing_class"] for r in rows} == set(ROUTES)
            and {r["task_id"] for r in rows} == {f"T{i:02}" for i in range(1, 17)},
            "Task coverage")
    for route, count, approvals in zip(ROUTES, (3, 9, 4), (1, 1, 4)):
        group = [r for r in rows if r["routing_class"] == route]
        require(len(group) == count and sum(r["human_approval_required"] for r in group)
                == approvals, route + " counts")
    require(next(r for r in rows if r["task_id"] == "T12")["human_approval_required"],
            "External action approval")


def documentation():
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf8")
    fields = {}
    for line in citation.splitlines():
        if line and not line[0].isspace():
            key, _, value = line.partition(":")
            fields[key] = value.strip().strip('"')
    for key, value in {"cff-version": "1.2.0", "date-released": DATE, "url": SITE + "/",
                       "license": "CC-BY-4.0", "version": VERSION,
                       "repository-code": "https://github.com/codeaustral-oss/" + REPO}.items():
        require(fields[key] == value, "Citation " + key)
    require(fields["title"] and fields["message"] and "authors" in fields
            and "CodeAustral LLC" in citation, "Citation attribution")
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    start, front, body = readme.split("---\n", 2)
    require(not start and "license: cc-by-4.0" in front.splitlines()
            and "language:\n- en\n" in front and "tags:\n" in front, "Dataset card")
    tags = front.split("tags:\n", 1)[1].split("pretty_name:", 1)[0].splitlines()
    for tag in ("applied-ai", "curriculum", "llm-routing", "evaluation-rubrics", "education-benchmarks"):
        require("- " + tag in tags, "Missing tag " + tag)
    for route in ("/", "/curriculum", "/us", "/datasets", "/campus/sample/m-01"):
        require("(" + SITE + route + ")" in body, "Missing link " + route)
    license_text = (ROOT / "LICENSE").read_text(encoding="utf8")
    for term in ("CC-BY-4.0", "Creative Commons Attribution 4.0", "MIT License"):
        require(term in license_text, "Missing license " + term)


def integrity():
    brands = ("ai" + "clases", "aulas" + "deia")
    amount = r"(?:\d[\d,.]*\s*[km]?\+?|hundreds|thousands|millions)(?:\s+of)?"
    people = r"(?:students?|learners?|enroll?ments?|graduates?|participants?)"
    claim = re.compile(rf"\b{amount}\s+(?:(?:active|happy|enrolled|registered)\s+)?{people}\b"
                       rf"|\b{people}\s*(?:enrolled|trained|served|count|total)?\s*[:=]?\s*{amount}\b"
                       rf"|\b(?:enrolled|graduated|trained)\s+(?:over\s+)?{amount}\b", re.I)
    for path in ROOT.rglob("*"):
        if {".git", "__pycache__", ".venv"}.intersection(path.relative_to(ROOT).parts):
            continue
        if path.is_file():
            content = path.read_text(encoding="utf8").casefold()
            require(not any(b in content for b in brands) and not claim.search(content),
                    f"Unrelated brand or enrollment claim in {path.name}")


def main():
    checks = [
        ("Curriculum", curriculum, ""),
        ("Tuition", tuition, "7 offers, 2026-12-26, $190 finite"),
        ("Routing", routing, "16 tasks, 6 modules, 6 approval gates"),
        ("Data package", check_package, "6 sizes and SHA-256 hashes, 3 CSV schemas"),
        ("Documentation", documentation, "CFF, dataset card, links and licenses"),
        ("Integrity", integrity, "Brand and enrollment claim scan"),
    ]
    print("Check          Result  Details")
    print("-" * 66)
    for name, check, detail in checks:
        try:
            result = check()
        except (ValueError, KeyError, TypeError, OSError, csv.Error, AttributeError) as exc:
            print(f"{name:<14} FAIL    {exc}")
            return 1
        print(f"{name:<14} PASS    {result or detail}")
    print("100% PASS | 47 CSV/JSON records | 150 hours | 63 videos | 8,437 seconds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
