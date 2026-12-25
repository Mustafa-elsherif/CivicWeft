# CivicWeft

**Ask a public data question in Arabic or English and inspect every number.**

[Open the dashboard](https://mustafa-elsherif.github.io/CivicWeft/) · [Evaluation](docs/EVALUATION.md) · [Data sources](docs/DATA.md) · [Request a pilot](SERVICES.md)

![Build status](https://github.com/Mustafa-elsherif/CivicWeft/actions/workflows/checks.yml/badge.svg)

اسأل عن استخدام الإنترنت أو الكهرباء أو مياه الشرب أو الصرف الصحي. اختار دولتين أو سنتين للمقارنة، وراجع مصدر كل رقم. لو السنة مش محددة، الأداة بتختار أحدث سنة فيها بيانات للطرفين.

![Arabic dashboard comparing electricity access in Egypt and Kenya](docs/dashboard.png)

A newsroom comparing access to electricity in Egypt and Kenya in 2020 gets **100.00%** and **71.50%**. The reported difference is **−28.50 percentage points** in that order. Each value carries its own country, series, year and provider. A gap in the time series stays visible.

The snapshot spans **16 countries × 4 indicators × 15 years** from 2010 through 2024. National averages cannot describe a neighborhood or explain why access changed.

## Try it locally

Run from the repository root with Python 3.12. The default query engine and dashboard use the bundled snapshot without API keys.

```sh
python -m civic 'Egypt and Kenya electricity 2020' --lang en
python -m civic 'مياه الشرب في مصر 2010 و 2024' --lang ar
python -m http.server 8080 --directory web --bind 127.0.0.1
```

Open [localhost](http://127.0.0.1:8080). The browser runs the router and retrieval locally. Its model panel replays recorded CPU runs. Live neural generation is available in the Python CLI.

## How a question becomes a brief

![How it works. Question: Arabic or English. Countries and years are found first. Topic: A trained classifier picks the indicator (Out of scope: refused). Lookup: The exact cell, aligned to the latest shared year (No data: the gap is shown). Arithmetic: Differences are worked out before any text is written. Answer: An approved wording, with country, series, year and provider.](docs/diagrams/how-it-works.webp)

1. Normalize text, resolve countries and years, and reject unsupported comparisons.
2. Classify character n-grams with TF-IDF and balanced logistic regression trained on 84 authored phrases. Python and JavaScript share JSON weights and scope rules.
3. Retrieve exact indicator cells. Align the latest shared year when needed. Compute changes in Python or JavaScript before generating text.
4. Render a cited template or let a local language model select an approved wording. Missing data and rejected questions skip generation.

This is structured retrieval-augmented generation with a bounded planner. The router is trained here. The optional decoder uses pretrained Qwen2.5-0.5B-Instruct Q4_K_M. The model cannot invent a new sentence outside the approved set. A wrong topic can still produce a fluent answer, so review the evidence.

## Install the MCP server and training tools

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python server.py
```

The server waits for an MCP client over stdio. Configure the client with absolute paths to your environment and checkout.

```json
{
  "mcpServers": {
    "civicweft": {
      "command": "/path/to/CivicWeft/.venv/bin/python",
      "args": ["/path/to/CivicWeft/server.py"]
    }
  }
}
```

Use `catalog` for supported selectors, `ask_indicator` for a question, `compare` for a pair or `series` for a trend with missing years. All four tools are read-only. See [security boundaries](SECURITY.md).

## Run the optional local model

Install a compatible CPU build in your virtual environment. Building from source requires a native compiler and CMake. Provisioning downloads a 491 MB [GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF) and checks the pinned size and SHA-256 before use.

```sh
python -m pip install -r requirements-llm.txt
python -m civic.model
python -m civic 'استخدام الإنترنت في مصر ٢٠٢٤' --lang ar --llm
python -m civic.replay
```

## Reproduce the development results

Use the full checkout with Node 24 and the installed Python dependencies. Training updates the router. Evaluation and export regenerate the reports and parity fixtures.

```sh
python -m civic.train
python -m civic.evaluate
python -m civic.challenge
python -m civic.export
python -m civic.audit > web/coverage.csv
python -m unittest discover -s tests -v
node --test
```

Run `python -m civic.ingest` only for an intentional online snapshot refresh. Review changes to sources and values, then regenerate the recorded runs and check the tests before publishing. GitHub Actions checks both runtimes and two browser sizes before deploying only the web directory.

## Ownership and reuse

Built by [Mustafa ElSherif](https://github.com/Mustafa-elsherif). Original code is under the [MIT license](LICENSE). Keep [data attribution](docs/DATA.md) with redistributed indicators. Model weights are distributed separately by their publisher.
