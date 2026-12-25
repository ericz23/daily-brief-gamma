# Daily Brief Gamma

This repository stores the instructions, configuration, source records and examples for a daily interactive news edition. The current runner is an agent session with web research and an authorized Gamma connector. A repository commit does not create a recurring task or give GitHub Actions access to the session's connected accounts.

## Start a run

1. Read `README.md`, the configured defaults, the edition schema, and the four prompts in `prompts/` in order: research, narrative, Gamma design, review.
2. Establish the requested edition date, IANA timezone and a fixed reporting cutoff. Use the user's configured timezone rather than the execution host's timezone. Record the cutoff as a timezone-aware ISO timestamp.
3. Inspect the dated edition record and recent run notes. Resume a known generation or edit job; an uncertain response or timeout does not justify creating a second paid job. When revising an existing edition, use its Gamma URL.
4. Check the capabilities and account selection of the tools actually available to this run. The pilot used Gamma's connector with `format: "html"` and `quality: "max"`. Verify those parameters are still accepted. The repository does not assume that a REST endpoint supports the same features.

Complete the work already authorized by the user or the configured scheduled task. Ask only for missing information or access that is necessary to proceed. Never put account connection IDs, tokens, cookies, API keys or browser session data in tracked files.

## Editorial standard

- Select consequential developments across the configured scope. Prefer a smaller set of well-supported stories to stale filler. A follow-up must say what changed today.
- Read the actual reports. Prefer primary evidence and reliable independent reporting. Syndicated copies of one wire story are one source, not corroboration.
- Separate event date, publication date, source access time and the edition cutoff. Never invent an exact timestamp. Label older events, changing snapshots and forecasts where they appear.
- Attribute claims and keep uncertainty in the headline when it changes the story's meaning. A proposal, official assessment, allegation, forecast and completed event are different states.
- Let the day's reporting determine the narrative. A guided sequence can connect human stakes, time or place without claiming unrelated events share one cause.
- Write short, concrete sentences. Use brief headlines and roughly 25–45 words of initial explanatory copy per scene where possible. Keep details optional; keep essential qualifications visible.
- Store concise paraphrases, source URLs and metadata. Do not archive full news articles or use long quotations. Respect the source's applicable reuse limits.

## Visual and interaction standard

Every control should change what the reader can understand: compare supported views, reveal a breakdown, distinguish observation from forecast, or show a genuine image layer. Avoid controls that only repeat a selection, fake polls, invented measurements and decorative dashboards.

Use exact source numbers for charts, with units, dates, denominators and rounding labels. Two lower-bound counts cannot establish a percentage share. Do not mix snapshots with different times or populations into a trend. Do not invent routes, map boundaries or a causal relationship for a visual.

Use attributable visual assets. Mark original illustrations as illustrations, preserve image credits and distinguish an image selected today from a discovery made today. Keep this baseline silent: no soundtrack, embedded music or autoplay media.

Build a readable straight-through path as well as chapter navigation. Require working semantic controls, keyboard access, adequate contrast, sensible phone layouts, reduced-motion handling and clear image fallbacks. Show the edition cutoff and link the underlying evidence.

## Records and generation

Maintain `editions/<date>/edition.json` according to the repository schema. Resolve every story's and data point's `source_ids` to the source register. Use the schema's allowed values for `status` and `kind`; describe any additional qualification in the short supporting notes.

Keep a concise research brief, narrative plan and audit note beside the edition record. Source notes should retain important reporting qualifications and any data conversions. Record returned generation/edit job IDs in the run notes promptly so an interrupted run can resume.

Before generation, run:

```bash
python scripts/validate_edition.py editions/<date>/edition.json
```

Give Gamma the verified factual packet and the desired reader experience. Request Max explicitly through the currently supported parameter. Inspect warnings; do not silently downgrade or call a pending generation complete. Poll the existing job according to the connector's instructions, then store the completed URL in `gamma.url`.

## Review and delivery

Read back the generated content. Check the reporting, numbers, visual claims, default-view wording and control behavior. Use one consolidated correction pass when practical, then re-read the result. Keep `review.status` at `needs_changes` if material defects remain.

Record what was checked independently, what the generation service reported, and what was not checked. A source-code review is not a hosted click-through test. A `passed` editorial decision must not imply broader testing than the audit actually records.

Validate the final edition record. Deliver the completed Gamma URL, a short description of the experience, the cutoff and any material review limit. Archive the audit and the returned output when available. Enable a schedule, publish publicly or change sharing only within the user's requested scope.
