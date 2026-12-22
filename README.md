# Housing Intelligence — independent prototype
Toronto public-record review queue; technical pipeline unchanged. See build.py and benchmark.csv. Original data sources: https://open.toronto.ca/dataset/apartment-building-registration/ and https://open.toronto.ca/dataset/apartment-building-evaluation/.

## Commercial model
Run `python finance.py` to reproduce scenarios. Open index.html locally or deploy as a static site. All integrated scenario inputs are hypothetical, not company disclosures. Annual average paid units, year-end cash flows, no terminal value, taxes or working capital. Validation cost is included in integrated scenarios. Standalone uses the original deck's 2/5/10% ramp; previous website used a linear ramp, explaining the changed NPV. No verified customer savings or payback. No live PMS integration.

- Standalone Toronto: [260335, 2, 5, 10, 1, 0.25, 300000, 500000, 0, 12]
- Integrated downside: [250000, 2, 5, 10, 1, 0.35, 300000, 500000, 45000, 12]
- Integrated base: [500000, 2, 5, 10, 1.5, 0.25, 200000, 350000, 45000, 12]
- Integrated upside: [750000, 3, 8, 15, 1.75, 0.25, 200000, 350000, 45000, 12]