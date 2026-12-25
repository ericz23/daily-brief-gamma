# Getting started

The working execution path is a connected ChatGPT/Codex session → web research → narrative → Gamma MCP → review. The pilot used Gamma's HTML format at Max quality. Run the commands below from the repository root.

## Requirements

The local helpers require **Python 3.11+** and an available IANA timezone database. They use the Python standard library; no dependency packages or service credentials are needed for preparation or validation.

To produce an edition, use a ChatGPT/Codex environment with web research and the intended Gamma connection available. Continuing in the existing connected host needs no new API keys. Read [AGENTS.md](../AGENTS.md) for the editorial and execution rules.

## Prepare and run an edition

The example creates a manifest and run brief only. Its date, cutoff and Costa Rica timezone are illustrative; a permanent daily time and timezone have not been selected. The helper does not research news, call Gamma or activate a schedule.

```bash
python scripts/prepare_edition.py --date 2026-12-26 --cutoff 2026-12-26T20:45:00Z --timezone America/Costa_Rica
```

Give the generated `editions/2026-12-26/run.md` to the connected agent:

> Read AGENTS.md and editions/2026-12-26/run.md. Run the edition through research, narrative, Gamma Max HTML generation and review, preserving the stated cutoff and source evidence.

Review the completed experience, then commit the source record and audit. The design standard is brief default copy, a coherent reading journey, visible uncertainty and interactions that explain evidence. Source details remain available without filling every scene with prose.

## Validate the records and helpers

```bash
python scripts/validate_edition.py editions/2026-12-25/edition.json --ready
python -m unittest discover -s tests
```

Validation checks the edition record's structure and consistency. It does not establish factual accuracy, source credibility or rendered behavior; those remain part of the editorial review.

The validator compares exact publication timestamps with the cutoff. Date-only source metadata requires editorial review because its timezone and time of day are unknown. The schema documents the record format; the Python validator enforces its essential fields plus cross-field rules without a third-party schema engine.

## Project map

| Path | Purpose |
| --- | --- |
| [AGENTS.md](../AGENTS.md) | Durable project instructions and quality standards |
| [prompts/](../prompts/) | Research, narrative, Gamma design and review stages |
| [config/](../config/) | Edition defaults and disabled scheduling configuration |
| [schemas/](../schemas/) | Edition-record contract |
| [scripts/](../scripts/) and [tests/](../tests/) | Local preparation and validation helpers |
| [.github/workflows/](../.github/workflows/) | Validation CI |
| [editions/](../editions/) | Dated records, audits and available generated outputs |
| [Automation](automation.md) | Runner choices, scheduling and authentication boundaries |

## Preserved pilot

[Open the December 25, 2026 Gamma edition](https://gamma.app/docs/2jg5xxcp56b00fs?source=mcp&client=chatgpt): **A day off. An unfinished world.**

The archive contains the [edition record](../editions/2026-12-25/edition.json), [audit](../editions/2026-12-25/audit.md) and [HTML copy](../editions/2026-12-25/experience.html). The HTML references external fonts and images; it is not an asset-complete offline copy. The audit retains the source register, corrections and verification evidence. Independent hosted click-through testing was not completed; Gamma's own reported checks are identified separately.

## Automatic runs

Validation CI is included; recurring news generation remains disabled. A scheduled host task can later read the durable instructions and archive each run. Moving execution to GitHub Actions requires its own runtime and authorization; committing this project does not transfer existing connector sessions. Read [Automation](automation.md) before adding a runner.
