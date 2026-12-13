# Network flow reconciliation

**VIDRARCH / Security Systems Engineer** · [Engineering portfolio](https://vidrarch.github.io/lab.html)

Compare observed logical flows with a proposed segmentation allowlist. This offline exercise never contacts an endpoint or modifies policy.

## Run locally

Use Python 3.11 or newer from this folder. No packages, network access or credentials are required.

```sh
python -m unittest -v
python review.py sample.json
```

Open `report.html` locally. Rename the previous report before rerunning. The program refuses to overwrite a file. Compare the ordered sample outcomes with **Unknown, Clear, Review**.

## Data and interpretation

Flow keys are directional and exact. Duplicate observations collapse into one. Use normalized zone aliases. NAT, scheduled jobs, sensor gaps and return traffic can change interpretation. An unobserved approval alone is insufficient reason to remove access.

Use [sample.json](sample.json) as the input contract. Keep the same field names and types. A malformed record can stop the batch. Keep real inputs outside this checkout. Reports can contain input labels.

```mermaid
flowchart LR
  A[Local JSON] --> B[Validate records]
  B --> C[Apply review rules]
  C --> D[Escaped HTML report]
  D --> E[Human review]
```

## Verification

[Tests](test_review.py) cover expected outcomes, malformed input, escaped HTML and a rule boundary. See [review.py](review.py) for the complete decision logic. These examples make no changes to security settings.
