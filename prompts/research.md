# 1. Research the edition

## Inputs

Read the project defaults, requested edition date and cutoff, configured timezone, and the most recent edition if available. Discover the web-research tools currently available. This stage uses no paid Gamma generation.

## Task

Research the news that matters within the configured scope as of the fixed cutoff. Search broadly, then read the strongest original reports and relevant primary documents. Follow a promising lead to its evidence rather than treating a search snippet as a verified article.

For each candidate, establish:

- What happened, who is affected, and what is new for this edition.
- Event date versus publication date, with exact times only when the source supplies them.
- The source of each key claim and whether it is confirmed, attributed, disputed, proposed, estimated or forecast.
- Any useful quantitative evidence, including units, population, time window, lower/upper bounds and uncertainty.
- Whether a visual or interaction would help explain the evidence.

Prefer primary documents plus independent reporting where practical. Count syndicated copies as the same report. If a page is inaccessible, use an accessible source or omit the unsupported detail. Do not fill gaps from memory or treat an article's publication date as the event date.

Exclude developments after the cutoff. When a rolling page has changed, identify the issuance or update actually used. Older context can support a current story, but must be labeled. A quiet news day does not require recycled stories presented as new.

## Output

Update `editions/<date>/edition.json` with candidate or selected stories, a source register, and sourced data points, following the schema. Keep IDs stable and use the schema's permitted classifications. Add short research notes beside the record covering uncertainties, conflicts, omissions, source time limits and any calculations.

Store concise paraphrases and links, not complete articles. Preserve original numeric precision in notes when the display will be rounded. Leave the narrative and design decisions for the next stage. Validate the edition record before handing it onward.
