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
- ai-adoption
pretty_name: TakeAICourse Applied AI Curriculum & Workplace LLM Routing Benchmarks (2027 Edition)
size_categories:
- n<1K
---

# Applied AI curriculum and workplace benchmarks

**2027 edition · Updated 2027-01-01 · Version 2027.01.01**

Use these five open datasets to inspect the 24-week Applied AI workload, compare training costs and billing models across 12 providers, inspect primary-source global AI adoption timelines, and decide which workplace AI tasks require deterministic checks or human review. [TakeAICourse](https://takeaicourse.com/) publishes these datasets and appears in the tuition benchmarks. CodeAustral LLC (Delaware, USA) operates TakeAICourse as a private continuing-education program led by [Gerardo Salazar](https://takeaicourse.com/authors/gerardo-salazar). Its non-accredited diploma and opt-in public project portfolio support SHA-256 verification. The credential carries no state or university accreditation.

[Dataset catalog](https://takeaicourse.com/datasets) · [Curriculum](https://takeaicourse.com/curriculum) · [Documentation](https://takeaicourse.com/docs) · [Changelog](https://takeaicourse.com/changelog) · [US program information](https://takeaicourse.com/us) · [Open first-week sample](https://takeaicourse.com/campus/sample/m-01) · [Contact](https://takeaicourse.com/contact)

Every CSV and JSON file in `data/` matches the live CC BY 4.0 downloads published at `https://takeaicourse.com/datasets/*.{csv,json}` row-for-row. [datapackage.json](datapackage.json) documents every CSV field definition, exact byte size, and SHA-256 digest.

## Applied AI curriculum (`applied-ai-curriculum-2027`)

[CSV](data/applied-ai-curriculum-2027.csv) · [JSON](data/applied-ai-curriculum-2027.json)

24 weekly rows across six modules derived directly from the program curriculum (`150` total guided hours, `63` captioned English video lessons, `8,437` video seconds).

| Module | Weeks | Workload (hours) | Videos | Video seconds | Min dwell | Pass score |
|---|---|---:|---:|---:|---:|---:|
| M-01 AI Foundations & Modern LLMs | W01–W04 | 24 | 13 | 1,928 | 10 d | 75/100 |
| M-02 Research, Writing & Visual Creation | W05–W08 | 24 | 13 | 2,186 | 10 d | 75/100 |
| M-03 Data, Spreadsheets & Practical Coding | W09–W12 | 24 | 9 | 868 | 10 d | 75/100 |
| M-04 Building Real Apps & Websites with AI | W13–W16 | 24 | 9 | 793 | 10 d | 75/100 |
| M-05 AI Agents, MCP & Automated Workflows | W17–W20 | 24 | 9 | 1,771 | 10 d | 75/100 |
| M-06 Capstone: Ship & Defend Your AI Project | W21–W24 | 30 | 10 | 891 | 14 d | 80/100 (human review) |
| **Total** | **24 weeks** | **150** | **63** | **8,437** | — | — |

## AI training tuition benchmark (`ai-training-tuition-benchmark-2027`)

[CSV](data/ai-training-tuition-benchmark-2027.csv) · [JSON](data/ai-training-tuition-benchmark-2027.json)

**Snapshot date: 2026-12-26.** Eight rows comparing tuition, billing cadence, access windows, verification methods, and US employer reimbursement context. Prices may vary by region or promotion; university and bootcamp bands are illustrative category estimates. Under [IRS Publication 15-B](https://www.irs.gov/publications/p15b) Section 127, the federal tax-free educational assistance exclusion is **$5,250 for tax year 2026**, increasing to **$5,400 for taxable years beginning in 2027** under [IRS Revenue Procedure 2026-35](https://www.irs.gov/pub/irs-drop/rp-26-35.pdf) (IRB 2026-48). Confirm eligibility with your employer's plan administrator.

| Program or category | Billing model | USD reference | Access window | Primary source |
|---|---|---|---|---|
| TakeAICourse Applied AI Program (Single Payment) | One-time finite payment | $190 (€190 parity) | 12 months | [takeaicourse.com/enroll](https://takeaicourse.com/enroll) |
| TakeAICourse Applied AI Program (Finite Installments) | Finite Stripe schedule (3×$69, 6×$39, 12×$22; auto-stops) | $207–$264 total | 12 months | [takeaicourse.com/enroll](https://takeaicourse.com/enroll) |
| Coursera Plus (Annual) | Recurring annual subscription (auto-renews) | $399/yr | While subscribed | [coursera.org/courseraplus](https://www.coursera.org/courseraplus) |
| DataCamp Premium (Annual) | Recurring annual subscription (auto-renews) | $300/yr ($25/mo billed annually) | While subscribed | [datacamp.com/pricing](https://www.datacamp.com/pricing) |
| DeepLearning.AI Specializations on Coursera | Recurring monthly subscription (auto-renews) | $49/mo ($294 across 6 months) | While subscribed | [deeplearning.ai/courses](https://www.deeplearning.ai/courses/) |
| US University Executive AI Certificates | One-time cohort tuition | $2,500–$4,200 | 6–12 week cohort | [IRS Pub. 15-B](https://www.irs.gov/publications/p15b) |
| Live US Applied AI Bootcamps | One-time tuition or financing | $6,000–$15,000 | 12–24 week live cohort | [IRS Pub. 15-B](https://www.irs.gov/publications/p15b) |
| Self-Study YouTube & Public Docs | Free / ad-supported | $0 | Indefinite | [YouTube comparison](https://takeaicourse.com/compare/takeaicourse-vs-youtube-self-study) |

## Workplace LLM routing rubric (`llm-workplace-routing-rubric-2027`)

[CSV](data/llm-workplace-routing-rubric-2027.csv) · [JSON](data/llm-workplace-routing-rubric-2027.json)

Sixteen concrete workplace tasks (`T01`–`T16`) spanning all six modules (`M-01`–`M-06`), classifying deterministic-first, hybrid, and LLM-assisted execution patterns, primary failure modes, mandatory verification checks, and human review gates.

| Classification (`deterministic_vs_llm`) | Tasks | Human review required | Representative task |
|---|---:|---:|---|
| `Deterministic` / `Deterministic first` | 2 | 2 | `T02` Invoice tax and line-item reconciliation (`M-03`, `W09`) |
| `Hybrid` | 8 | 7 | `T01` Booking capacity and availability confirmation (`M-01`, `W01`) |
| `LLM` | 6 | 5 | `T03` Contract clause extraction from executed PDFs (`M-02`, `W05`) |
| **Total** | **16** | **14** | |

## Global AI adoption & historical tech timeline (`global-ai-adoption-vs-early-timeline-2027`)

[CSV](data/global-ai-adoption-vs-early-timeline-2027.csv) · [JSON](data/global-ai-adoption-vs-early-timeline-2027.json)

Sixteen primary-source benchmarks (`A01`–`A08`, `H01`–`H05`, `C01`–`C03`) tracking global connectivity, working-age generative AI diffusion, US chatbot adoption, enterprise pilot ROI gaps, historical 50%-adoption technology S-curves, and US career longevity. Used directly by TakeAICourse's interactive [How Early Are You? calculator](https://takeaicourse.com/early).

## AI course competitor pricing & billing matrix (`ai-course-competitor-pricing-2027`)

[CSV](data/ai-course-competitor-pricing-2027.csv) · [JSON](data/ai-course-competitor-pricing-2027.json)

Twelve AI learning paths comparing first-year USD pricing, auto-renewal behavior, guided hours, mandatory human capstone review, and credential verification methods. Pairs directly with the [2027 AI Course Fees Guide](https://takeaicourse.com/answers/artificial-intelligence-course-fees-2027) and [program comparisons](https://takeaicourse.com/compare).

## Validate locally

Run from the repository root with Python 3.9 or later (standard library only, no network access required):

```sh
python3 tests/validate_datasets.py
```

The validator checks release totals, CSV and JSON parity across all 5 datasets (76 total records), Frictionless Data Package schemas and SHA-256 digests, CFF metadata, dataset card frontmatter, and integrity rules. Optionally set `TAKEAICOURSE_CURRICULUM_JSON` to cross-check every weekly row against a local `curriculum.json` source file.

## Cite and reuse

```text
CodeAustral LLC and TakeAICourse (2027-01-01).
TakeAICourse Applied AI Curriculum & Workplace LLM Routing Benchmarks (2027 Edition).
Version 2027.01.01. https://takeaicourse.com/datasets
```

See [CITATION.cff](CITATION.cff) and [LICENSE](LICENSE). Datasets and documentation are licensed under **CC BY 4.0**; verification scripts under `tests/` use the **MIT License**.
