# 3. Build the Gamma experience

## Inputs

Use the validated edition record, research notes, narrative plan and any verified visual-asset URLs. Read the currently available Gamma tool instructions before generation. This prompt describes the desired finished experience; it is not content to display to readers.

## Generation brief

Create a finished interactive news feature for the edition's date and cutoff. Use the verified factual packet exactly for claims, numbers, dates and source attribution. Give the page a distinctive editorial design and a coherent guided path. Design around the reporting rather than adding unsupported news or decorative statistics.

Use short headlines, concise passages, large visual compositions and optional detail. Vary the scenes instead of repeating a grid of text cards. Keep essential qualifications visible. Include a clear cutoff label, chapter navigation, reading progress where useful, and source links near the relevant reporting.

Implement purposeful controls with real behavior. Suitable examples include a sourced budget breakdown, observation/forecast views, an evidence comparison, or genuine telescope-image layers. A working control must change the relevant visual, caption or explanation. Reading straight through should still make sense.

Draw precise charts from the supplied values. Label units, dates and rounding. Use actual distinct assets for image-layer comparisons; do not substitute colored filters or invented images. Preserve credit lines. Mark editorial illustrations clearly. Keep the baseline silent, with no music or autoplay media.

Require responsive layout, semantic buttons, keyboard access, visible focus, adequate contrast, reduced-motion support, meaningful alternative text and honest missing-image fallbacks. Avoid production jargon in the reader's experience.

## Execute and record

The established connector workflow requests `format: "html"` and `quality: "max"`. Confirm those options in the current callable schema; report a capability mismatch before substituting another output format or quality level. Do not infer REST support from the connector.

Pass the desired outcome, factual packet, source links and verified asset URLs to Gamma. Save the returned job ID in `gamma.generation_id` and run notes immediately, and set `gamma.status` to `pending`. Open the supported progress panel when available. Resume polling that job until it completes or fails; do not submit another generation to check progress.

Inspect warnings and record the actual result. On completion, set `gamma.status` to `completed` and `gamma.url` to the finished experience, then move to review. On a confirmed failure, set `gamma.status` to `failed` and preserve the brief and specific error. A timeout alone is not a confirmed failure.
