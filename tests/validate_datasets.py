"""Offline release checks for the 2027-01-01 TakeAICourse benchmarks. Python 3.9+."""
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
DATA_DATE = "2026-12-26"
RELEASE_DATE = "2027-01-01"
VERSION = RELEASE_DATE.replace("-", ".")
SITE = "https://takeaicourse.com"
HOME = SITE + "/datasets"
REPO = "applied-ai-curriculum-benchmarks"
CUR = "applied-ai-curriculum-2027"
FEE = "ai-training-tuition-benchmark-2027"
TASK = "llm-workplace-routing-rubric-2027"
ADOPT = "global-ai-adoption-vs-early-timeline-2027"
COMP = "ai-course-competitor-pricing-2027"

COLUMNS = {
    CUR: [
        "week_code", "global_week", "month", "module_code", "module_title",
        "trimester", "unit_title", "unit_type", "estimated_hours", "video_count",
        "video_duration_seconds", "is_public_preview", "core_competency",
        "unlock_gate_title", "min_dwell_days", "passing_score", "requires_human_review",
    ],
    FEE: [
        "program_or_category", "billing_model", "usd_total_or_annual", "eur_parity",
        "access_window", "verification_method", "human_capstone_review",
        "irs_sec_127_notes", "credential_type", "snapshot_date", "primary_source_url",
    ],
    TASK: [
        "task_id", "workplace_task", "domain", "recommended_model_tier",
        "deterministic_vs_llm", "primary_failure_mode", "mandatory_verification_check",
        "human_review_required", "takeaicourse_module", "takeaicourse_week",
    ],
    ADOPT: [
        "metric_id", "category", "metric", "value", "denominator",
        "reference_period", "publisher", "source_url",
    ],
    COMP: [
        "provider", "billing_model", "year_one_usd", "auto_renews",
        "guided_hours", "human_capstone_review", "verification_type", "best_fit_for",
    ],
}
MODULES = {f"M-{i:02}" for i in range(1, 7)}
ROUTING_CLASSES = {"Deterministic", "Deterministic first", "Hybrid", "LLM"}


def field_type(dataset, key):
    if key in ("is_public_preview", "requires_human_review", "human_review_required", "auto_renews"):
        return "boolean"
    if dataset == COMP and key == "human_capstone_review":
        return "boolean"
    if key in ("global_week", "month", "estimated_hours", "video_count",
               "video_duration_seconds", "min_dwell_days", "passing_score"):
        return "integer"
    return "date" if key == "snapshot_date" else "string"


def read_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def source_rows(source):
    for m in source["modules"]:
        for w in m["weeklyUnits"]:
            videos = w["videos"]
            values = (
                f"W{w['globalWeek']:02}", w["globalWeek"], m["month"], m["code"], m["title"],
                m["trimester"], w["title"], w["type"], w["estimatedHours"], len(videos),
                sum(v["durationSeconds"] for v in videos), w["isPublicPreview"],
                m["coreCompetency"], m["unlockGate"]["title"], m["minDwellDays"],
                m["passingScore"], m["requiresHumanReview"],
            )
            yield dict(zip(COLUMNS[CUR], values))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_package():
    package = read_json(ROOT / "datapackage.json")
    require(package["profile"] == "data-package" and package["version"] == VERSION
            and package["created"] == RELEASE_DATE and package["homepage"] == HOME
            and package["licenses"][0]["name"] == "CC-BY-4.0", "Package metadata")
    expected = {f"data/{key}.{ext}" for key in COLUMNS for ext in ("csv", "json")}
    resources = package["resources"]
    require(len(resources) == len(expected) and {r["path"] for r in resources} == expected
            and len({r["name"] for r in resources}) == 10, "Resource inventory")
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
                    and all(f["type"] == field_type(path.stem, f["name"]) and f["description"].strip()
                            for f in fields), f"{path.name} schema")


def check_pair(key, count):
    data = read_json(ROOT / "data" / (key + ".json"))
    require(data["slug"] == key and data["updatedAt"] == DATA_DATE
            and data["license"] == "CC-BY-4.0"
            and data["publisher"] == "TakeAICourse (CodeAustral LLC)"
            and data["sourceRepository"] == "https://github.com/codeaustral-oss/" + REPO
            and data["columns"] == COLUMNS[key]
            and data["recordCount"] == count, f"{key} metadata")
    records = data["records"]
    with (ROOT / "data" / (key + ".csv")).open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        require(reader.fieldnames == COLUMNS[key], f"{key} header")
        rows = list(reader)
    require(len(records) == len(rows) == count, f"{key} row count")
    types = {"integer": int, "boolean": bool, "date": str, "string": str}
    for index, (row, record) in enumerate(zip(rows, records), 1):
        where = f"{key} row {index}"
        require(row.keys() == record.keys() == set(COLUMNS[key]), where + " fields")
        for field, value in record.items():
            require(type(value) is types[field_type(key, field)] and str(value).strip(),
                    f"{where} {field} type or missing value")
            expected = str(value).lower() if type(value) is bool else str(value)
            require(row[field] == expected, f"{where} {field} parity")
    return data


def curriculum():
    data = check_pair(CUR, 24)
    rows = data["records"]
    for i, row in enumerate(rows, 1):
        month = (i - 1) // 4 + 1
        require(row["global_week"] == i and row["week_code"] == f"W{i:02}"
                and row["module_code"] == f"M-{month:02}" and row["month"] == month,
                f"Week {i} sequence")
    for field, total in (("estimated_hours", 150), ("video_count", 63),
                         ("video_duration_seconds", 8437)):
        require(sum(row[field] for row in rows) == total, f"Total {field}")
    if SOURCE is not None and SOURCE.exists():
        original = list(source_rows(read_json(SOURCE)))
        require(len(original) == len(rows), "Source week count")
        for actual, source in zip(rows, original):
            for key, value in source.items():
                require(actual[key] == value, f"Source drift {actual['week_code']} {key}")
        return "24/24 weeks match curriculum.json (17 fields each)"
    return "24 weeks, 150 hours, 63 videos, 8,437 seconds"


def tuition():
    data = check_pair(FEE, 8)
    rows = data["records"]
    for row in rows:
        url = urlsplit(row["primary_source_url"])
        require(url.scheme == "https" and url.hostname and "." in url.hostname
                and not re.search(r"\s", url.geturl()) and row["snapshot_date"] == DATA_DATE,
                row["program_or_category"])
    own = rows[0]
    require(own["usd_total_or_annual"] == "$190" and "finite" in own["billing_model"].lower()
            and own["primary_source_url"] == SITE + "/enroll", "TakeAICourse single payment")
    joined = json.dumps(data)
    require("$5,250" in joined and "$5,400" in joined and "2026-35" in joined,
            "IRS Sec. 127 2026/2027 cap")


def routing():
    rows = check_pair(TASK, 16)["records"]
    require({r["takeaicourse_module"] for r in rows} == MODULES
            and {r["deterministic_vs_llm"] for r in rows}.issubset(ROUTING_CLASSES)
            and {r["task_id"] for r in rows} == {f"T{i:02}" for i in range(1, 17)},
            "Task coverage")
    approvals = sum(1 for r in rows if r["human_review_required"])
    require(approvals == 14, f"Expected 14 human review gates, got {approvals}")


def adoption():
    rows = check_pair(ADOPT, 16)["records"]
    for row in rows:
        url = urlsplit(row["source_url"])
        require(url.scheme == "https" and url.hostname and "." in url.hostname, row["metric_id"])


def competitor_pricing():
    rows = check_pair(COMP, 12)["records"]
    own = rows[0]
    require(own["year_one_usd"] == "$190" and own["auto_renews"] is False
            and own["human_capstone_review"] is True, "TakeAICourse competitor anchor")


def documentation():
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    fields = {}
    for line in citation.splitlines():
        if line and not line[0].isspace():
            key, _, value = line.partition(":")
            fields[key] = value.strip().strip('"')
    for key, value in {"cff-version": "1.2.0", "date-released": RELEASE_DATE, "url": SITE + "/",
                       "license": "CC-BY-4.0", "version": VERSION,
                       "repository-code": "https://github.com/codeaustral-oss/" + REPO}.items():
        require(fields[key] == value, "Citation " + key)
    require(fields["title"] and fields["message"] and "authors" in fields
            and "CodeAustral LLC" in citation, "Citation attribution")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    start, front, body = readme.split("---\n", 2)
    require(not start and "license: cc-by-4.0" in front.splitlines()
            and "language:\n- en\n" in front and "tags:\n" in front, "Dataset card")
    tags = front.split("tags:\n", 1)[1].split("pretty_name:", 1)[0].splitlines()
    for tag in ("applied-ai", "curriculum", "llm-routing", "evaluation-rubrics", "education-benchmarks"):
        require("- " + tag in tags, "Missing tag " + tag)
    for route in ("/", "/curriculum", "/docs", "/changelog", "/us", "/datasets", "/campus/sample/m-01", "/contact"):
        require("(" + SITE + route + ")" in body, "Missing link " + route)
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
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
            content = path.read_text(encoding="utf-8").casefold()
            require(not any(b in content for b in brands) and not claim.search(content),
                    f"Unrelated brand or enrollment claim in {path.name}")


def main():
    checks = [
        ("Curriculum", curriculum, ""),
        ("Tuition", tuition, "8 rows, 2026-12-26, $190 finite, IRS $5,250/$5,400"),
        ("Routing", routing, "16 tasks, 6 modules, 14 human review gates"),
        ("Adoption", adoption, "16 primary-source adoption & timeline benchmarks"),
        ("Competitors", competitor_pricing, "12 AI course pricing & billing rows"),
        ("Data package", check_package, "10 sizes and SHA-256 hashes, 5 CSV schemas"),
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
    print("100% PASS | 76 CSV/JSON records | 5 datasets | 150 hours | 63 videos | 8,437 seconds")
    return 0


if __name__ == "__main__":
    sys.exit(main())
