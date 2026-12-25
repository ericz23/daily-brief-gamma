# 4. Review, correct and deliver

## Inputs

Use the completed Gamma URL, the edition record, research notes and narrative plan. Read the generated content through the authorized connector. Inspect the rendered experience when access and tools allow.

## Editorial review

Compare the output with the verified packet. Check that:

- New claims have evidence, all source links support the nearby claim, and key attribution remains visible.
- Headlines preserve uncertainty and distinguish proposals, forecasts, allegations and completed events.
- Event dates, publication dates, snapshots and the reporting cutoff have not been confused.
- Numbers retain their units, population, time basis and precision. Ratios have compatible denominators. Lower bounds are not converted into exact shares.
- The narrative is understandable without implying unsupported causation. The default view is concise, and the optional detail has a reason to exist.
- Images are the intended assets, have credits and accurate captions, and do not imply that an illustration is documentary evidence.

## Interaction review

Try each type of control and check its resulting content. Review the straight-through reading path, chapter links, source disclosures, image fallbacks, keyboard use and representative desktop/phone widths. Verify that charts use the supplied numbers and that image switches select genuinely distinct assets.

When only HTML is available, inspect the interaction wiring, IDs, states, data and syntax. Record that as source-code review. Keep provider-reported test results separate from actions observed directly. Do not claim hosted usability, mobile appearance or image delivery was tested if it was not.

## Correction pass

Collect material problems into one clear, targeted edit request. Prefer precise factual and layout corrections to a full redesign. Edit the existing Gamma, record the edit ID in `gamma.edit_id` and run notes, and poll that operation to completion. Re-read the revised content and verify the fixes. Do not mark unresolved material defects as passed.

## Output

Update `review.status` and `review.notes` in the edition record. Write `audit.md` beside it with sources, data conversions, corrections, actual verification, remaining limits and provider-reported credit use when available. For a completed edition, run `python scripts/validate_edition.py editions/<date>/edition.json --ready`.

Return the finished Gamma link, the edition cutoff and a brief description of the experience. Include material limitations plainly. Save the durable edition record and audit; retain the generated HTML when the connector makes it available. Keep credential and browser-session material out of the archive.
