# Housing Intelligence

Portfolio intelligence for multifamily housing operators.

An independent product incubation case developed for EliseAI's New Verticals team, exploring how public-record intelligence can complement existing property management and maintenance workflows.

## Live Product Demo

[Launch Housing Intelligence](https://housingintelligence.vercel.app/)

## Product Overview

Housing Intelligence helps multifamily operators identify which buildings require closer review, understand the evidence behind each recommendation and prioritize limited maintenance resources.

The functional prototype includes:

- Portfolio intelligence and property-level insights
- Evidence-based building prioritization
- Maintenance planning and review workflows
- Interactive commercial and investment modeling
- Predictive model benchmarking and methodology

## Data & Analytical Performance

The prototype integrates real-world apartment building registration and inspection data from the City of Toronto.

| Metric | Result |
|---|---:|
| Registered buildings | 3,611 |
| Registered residential units | 328,273 |
| Private rental units | 260,335 |
| Evaluated buildings matched to registration records | 3,598 |
| Data matching rate | 99.6% |
| Temporal holdout observations | 1,821 |
| Low-score outcomes captured within 20% review capacity | 57.1% |
| Selected model ROC AUC | 0.805 |

A prior-inspection-score ranking approach outperformed the random forest benchmark on the temporal holdout, demonstrating the importance of empirical model selection over unnecessary algorithmic complexity.

## Commercial Opportunity

The proposed commercialization strategy positions Housing Intelligence as an integrated product add-on for existing multifamily accounts.

The interactive investment model evaluates eligible customer segments, product attach rates, pricing, incremental operating costs, development investment and three-year discounted cash flows.

| Scenario | Year 3 ARR | Three-Year NPV |
|---|---:|---:|
| Integrated downside | CAD $300K | −$1.01M |
| Integrated base case | CAD $900K | +$91K |
| Integrated upside | CAD $2.36M | +$1.79M |

Commercial scenarios are illustrative and do not represent disclosed EliseAI financials or validated customer demand.

## Proposed Validation Roadmap

A six-week validation sprint with a proposed CAD $45,000 budget cap:

- Weeks 1–2: Customer discovery, workflow assessment and data access
- Weeks 3–4: Shadow portfolio deployment, ranking evaluation and operational efficiency testing
- Weeks 5–6: Pricing experiments, paid-pilot commitments and investment reassessment

Production investment would be contingent on validated customer demand, measurable operational improvements and viable incremental economics.

## Technical Architecture

- Python: Data processing, feature engineering, model evaluation and financial modeling
- Scikit-learn: Predictive model benchmarking
- HTML, CSS and JavaScript: Interactive product experience and investment simulator
- Vercel: Public prototype hosting

## Repository Structure

| File | Description |
|---|---|
| index.html | Interactive product prototype |
| build.py | Data processing and analytical pipeline |
| finance.py | Commercial scenario and investment calculations |
| benchmark.csv | Model benchmarking results |
| summary.json | Aggregated analytical outputs |
| requirements.txt | Python dependencies |

## Data Sources

- [Apartment Building Registration](https://open.toronto.ca/dataset/apartment-building-registration/)
- [Apartment Building Evaluation](https://open.toronto.ca/dataset/apartment-building-evaluation/)

## Project Scope

Housing Intelligence is an independently developed product prototype and commercial feasibility study. It is not an official EliseAI product.

Investment Planning and Analytics & Methodology are included for leadership evaluation and would be excluded from the proposed customer-facing commercial release.

The prototype has not been integrated with live customer systems. Predictive performance reflects historical inspection outcomes rather than confirmed equipment failures or realized maintenance savings.
