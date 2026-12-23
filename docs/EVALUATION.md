# What the checks measure

The snapshot contains 940 observed values across 960 possible country, year and indicator combinations. To inspect missingness by series, download [coverage.csv](../web/coverage.csv). Missing values remain null. A comparison with one missing endpoint returns no difference. For two years we use later minus earlier. For two countries we use the second country minus the first in the reported evidence, rounding only after subtraction.

## Routing and abstention

| Development sample | Measured outcome |
|---|---|
| Arabic topic probes | 20 of 20 matched |
| English topic probes | 20 of 20 matched |
| Related unsupported requests | 9 of 12 accepted before scope refinement, 0 after |
| Supported challenge controls | 8 of 8 accepted after refinement |

The [topic probes](../data/probes.json) score the retrieved metric or 'other' when no evidence is returned. A matching topic does not check country, year, wording or source quality. The [challenge](../data/challenge.json) scores acceptance only. The earlier result is a development observation. The current code reproduces the refined policy. Both samples were visible during development and informed changes. They cannot estimate performance on unseen users. Test new dialects, spelling errors and out-of-scope requests separately before deployment.

## Language model

[Recorded runs](../web/runs.json) include six CPU decodes with four threads and two skipped generations. Median elapsed time among decodes was 13.50 seconds, range 8.63–23.37 seconds. Skipped requests are excluded from timing. The small sample describes this run only.

A free-form trial described an increase from a single observation. To prevent this failure, the decoder now chooses among precomputed factual sentences under a grammar. A membership check handles unexpected output. This limits expressiveness and cannot fix incorrect retrieval. Inspect the evidence for each answer.

## Reproduce from the repository root

```sh
python -m civic.evaluate
python -m civic.challenge
python -m civic.audit
python -m civic.export
python -m unittest discover -s tests -v
node --test
```

The JavaScript tests compare routing scores, status and evidence IDs against Python fixtures. The browser tests exercise the interface. These comparisons detect divergence between implementations. Shared mistakes need independent review.
