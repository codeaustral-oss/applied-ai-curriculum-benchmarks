---
license: cc-by-4.0
language:
- en
tags:
- applied-ai
- curriculum
- llm-routing
- evaluation-rubrics
- education-benchmarks
pretty_name: TakeAICourse Applied AI Curriculum & Workplace LLM Routing Benchmarks (2027 Edition)
size_categories:
- n<1K
---

# Applied AI curriculum and workplace benchmarks

**2027 edition · Released 2026-12-26 · Version 2026.12.26**

Use these datasets to compare weekly workload, model the cost of training and decide how to verify AI-assisted work. [TakeAICourse](https://takeaicourse.com/) publishes the data and appears in the tuition comparison. CodeAustral LLC (Delaware, USA) operates TakeAICourse as a private continuing-education program. Its non-accredited diploma and public project portfolio support SHA-256 verification. The credential carries no state or university accreditation.

[Dataset catalog](https://takeaicourse.com/datasets) · [Curriculum](https://takeaicourse.com/curriculum) · [US program information](https://takeaicourse.com/us) · [Open first-week sample](https://takeaicourse.com/campus/sample/m-01)

Each UTF-8 CSV has a matching JSON file with metadata and a `records` array. [datapackage.json](datapackage.json) lists field definitions, byte sizes and SHA-256 digests. Empty CSV cells map to JSON null.

## Applied AI curriculum

[Weekly CSV](data/applied-ai-curriculum-2027.csv) · [JSON with program totals](data/applied-ai-curriculum-2027.json)

The six-month program allocates 24 weeks across six modules. Each row comes from one weekly unit in the publisher's 2026-12-26 curriculum.json. Sum `estimated_hours` for workload. The `module_hours` value repeats on each week. Video runtime sums the durationSeconds values for lessons and covers only part of the workload.

| Module | Weeks | Workload (hours) | Videos | Video seconds |
|---|---|---:|---:|---:|
| M-01 AI Foundations & Modern LLMs | W01–W04 | 24 | 13 | 1,928 |
| M-02 Research, Writing & Visual Creation | W05–W08 | 24 | 13 | 2,186 |
| M-03 Data, Spreadsheets & Practical Coding | W09–W12 | 24 | 9 | 868 |
| M-04 Building Real Apps & Websites with AI | W13–W16 | 24 | 9 | 793 |
| M-05 AI Agents, MCP & Automated Workflows | W17–W20 | 24 | 9 | 1,771 |
| M-06 Capstone: Ship & Defend Your AI Project | W21–W24 | 30 | 10 | 891 |
| **Total** | **24 weeks** | **150** | **63** | **8,437** |

The program provides 12 months of access and a 14-day refund guarantee. Deterministic checks precede rubric assessment. Modules M-01 through M-05 require 75 points. The capstone requires 80 and human review.

## US and global English AI training tuition

[Tuition CSV](data/ai-training-tuition-benchmark-2027.csv) · [JSON with methodology](data/ai-training-tuition-benchmark-2027.json)

**Benchmark date 2026-12-26.** Compare the billing period before comparing prices. The numeric USD bounds cover one stated period. Multiply monthly prices by months subscribed. Blank hours mean no comparable estimate. The scenarios exclude temporary offers, taxes and financing charges.

| Offer or category | Reference cost in USD | Renewal or duration |
|---|---:|---|
| [TakeAICourse Applied AI Program](https://takeaicourse.com/enroll) | $190 once or €190 | Stops automatically |
| [Coursera Plus](https://www.coursera.org/courseraplus) | $399/year or $59/month | Auto-renews |
| [DataCamp Premium](https://www.datacamp.com/pricing) | $300/year at $25/month | Annual auto-renewal |
| [DeepLearning.AI via Coursera](https://www.deeplearning.ai/courses/) | $49/month | Auto-renews, $147–$294 over 3–6 months |
| [US executive AI certificates](https://executive.mit.edu/) | $2,500–$4,200 | One payment, 6–12 weeks |
| [Live US bootcamps](https://www.coursereport.com/) | $6,000–$15,000 | Fixed cohort, 12–24 weeks |
| [Self-study](https://www.youtube.com/) and official documentation | $0 | Open access |

TakeAICourse also offers 3 × $69 ($207), 6 × $39 ($234) or 12 × $22 ($264). Each plan ends at the selected count. An itemized USD receipt can support an employer L&D or Section 127 request. Confirm eligibility with the employer's plan administrator. See [IRS Publication 15-B, Educational Assistance](https://www.irs.gov/publications/p15b).

### How to interpret the sources

The publisher's curriculum supplies its own pricing. The other rows use reference rates and illustrative ranges for budgeting. They do not establish historical checkout prices, market averages or equivalent credentials. Check each linked provider for current terms.

- Coursera lists a regular annual rate alongside promotions. The DataCamp and DeepLearning.AI monthly assumptions may differ from live offers. For example, [DataCamp's comparison page](https://www.datacamp.com/pages/codecademy-vs-datacamp) quotes $28/month billed annually. A [DeepLearning.AI community discussion](https://community.deeplearning.ai/t/question-about-payment-method/570) provides historical context for $49/month.
- [MIT Sloan's AI strategy course](https://executive.mit.edu/course/artificial-intelligence/a056g00000URaa3AAD.html/) illustrates a six-week executive offering. Course Report is a directory. Check a school directly, such as [Fullstack Academy](https://www.fullstackacademy.com/tuition-cohort-dates), for cohort dates and discounts. Individual examples cannot establish the full category ranges.

## Workplace LLM routing and verification

[Task CSV](data/llm-workplace-routing-rubric-2027.csv) · [Task JSON](data/llm-workplace-routing-rubric-2027.json)

These 16 editorial recommendations cover all six modules. Join on `module_code` after selecting one row per module from the curriculum. Approval counts describe required decisions in this rubric. They do not measure observed model performance.

| Routing class | Tasks | Human approval required | Example |
|---|---:|---:|---|
| `deterministic_code` | 3 | 1 | Reconcile invoice totals in cents |
| `hybrid_llm_with_deterministic_checks` | 9 | 1 | Extract meeting actions and validate the schema |
| `llm_assisted_human_verified` | 4 | 4 | Check an executive brief against source pages |
| **Total** | **16** | **6** | |

Choose code for exact rules, a checked model for bounded language tasks and human review for interpretive decisions. Assess approval separately. For example, T12 requires a person to approve the exact email or refund before execution, even after automated checks pass.

## Validate locally

Run from the repository root with Python 3.9 or later. No dependencies or network access are required.

```sh
python3 tests/validate_datasets.py
```

The validator checks release totals, CSV and JSON parity, schemas, hashes and documentation. Optionally set `TAKEAICOURSE_CURRICULUM_JSON` to cross-check every weekly field against a local `curriculum.json` source file.

## Cite and reuse

```text
CodeAustral LLC and TakeAICourse (2026-12-26).
TakeAICourse Applied AI Curriculum & Workplace LLM Routing Benchmarks (2027 Edition).
Version 2026.12.26. https://takeaicourse.com/datasets
```

See [CITATION.cff](CITATION.cff) and [LICENSE](LICENSE). Data and documentation use CC BY 4.0. Credit the publisher, link to the license and identify changes. Verification code uses the MIT License.
