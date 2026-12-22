# Housing Intelligence

Portfolio intelligence and maintenance review prioritization for multifamily housing operators.

**[Explore the live product](https://housingintelligence.vercel.app/)** · Independent product incubation case study; not affiliated with EliseAI.

## Product

Search building records, prioritize inspections, inspect supporting evidence, record review notes and export queues. The standalone demonstration includes investment planning and technical analytics for leadership evaluation; these are not intended for the customer release. Review state is browser-local, not a shared cloud database.

## Evidence

The pipeline joins Toronto registration and inspection records using RSN. It retains 3,612 latest evaluated buildings, of which 3,598 match registration. The prediction target is the next observed inspection score below 80, within 30–1,095 days. This is an analytical threshold, not an official safety classification.

| Model | ROC AUC | Precision at 20% capacity | Recall at 20% capacity |
|---|---:|---:|---:|
| Prior-score ranking | 0.8053 | 19.78% | 57.14% |
| Random forest | 0.7608 | 18.41% | 53.17% |

The temporal outcome split uses 1,706 training pairs and 1,821 held-out pairs (126 positives). The simple rule wins and is the default prioritization approach. Results were reproduced from the supplied CSV snapshots. See `benchmark.csv` and `summary.json`.

## Reproduce

Install Python 3 and dependencies, then place the three original CSV snapshots in a local directory:

- Apartment Building Registration Data
- Apartment Building Evaluations 2023 - current
- Pre-2023 Apartment Building Evaluations

Sources: [Registration](https://open.toronto.ca/dataset/apartment-building-registration/) and [Evaluations](https://open.toronto.ca/dataset/apartment-building-evaluation/). Updated downloads may produce different results. Historical records are audited but not pooled with current scores.

```sh
python -m pip install -r requirements.txt
python build.py /path/to/csvs
python finance.py
```

Open `index.html` for the standalone application snapshot. The pipeline regenerates `portfolio.csv`, `holdout.csv`, `benchmark.csv`, `summary.json` and `data.js`; it does not automatically refresh the embedded application data. Raw CSV snapshots are not included.

## Architecture and limitations

CSV ingestion → cleaning and deduplication → temporal inspection pairs → training-only imputation → baseline and random forest → held-out evaluation → static browser application.

Repeat buildings may occur across the split; inspection selection bias, variable prediction horizons (median 754 days in holdout), and external-market generalization remain unresolved. Public inspections do not establish equipment failure, actual maintenance costs or customer demand. No live PMS integration, LLM service, authentication, cloud persistence or verified savings. The product is a prototype, not a production-ready service.

## Commercial decision

Validate before launch. The financial model uses illustrative CAD assumptions, not observed customer economics. A six-week pilot would test buyer pain, paid demand, review efficiency and willingness to pay. See `finance.py` for the transparent scenario calculation. No customer interviews or paid commitments are claimed.
