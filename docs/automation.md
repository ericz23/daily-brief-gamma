# Running and scheduling the workflow

## Current arrangement

GitHub stores the workflow and edition history. A connected ChatGPT/Codex session supplies research tools and Gamma access. Gamma creates the hosted interactive output; the agent reviews it and records the evidence and result.

The pilot verified the live connector path with `format: "html"` and `quality: "max"`. Future sessions should inspect their available tool schema because connector capabilities can differ between hosts. Gamma describes these platform differences in its [MCP documentation](https://developers.gamma.app/mcp/gamma-mcp-server.md).

Project rules live in `AGENTS.md`; the four stage prompts provide reusable detail. This follows the repository-guidance and MCP roles described in OpenAI's [customization overview](https://learn.chatgpt.com/docs/customization/overview).

## What is active

- Local edition preparation and validation helpers.
- A preserved pilot and its audit.
- GitHub Actions configuration for validation CI.

Recurring news generation is disabled in the project configuration. Preparing an edition creates its manifest and `run.md`; it does not start a paid generation. A schedule must be configured in an actual runner after the daily time and timezone are chosen.

## Runner choices

| Runner | How it uses this project | Operational requirement |
| --- | --- | --- |
| Connected chat or Codex session | Reads the repository and runs the stage prompts | Research tools and the intended Gamma connection are available in that session |
| Desktop scheduled task | Runs against a local project or worktree | The computer must be on, the app running and the project available on disk |
| Web scheduled task | Uses durable instructions and an accessible connected repository or uploaded context | It does not retain a local folder or worktree between runs |
| GitHub Actions agent job | Checks out the repository and runs a separately configured agent | Its own OpenAI and Gamma authentication, tools and execution setup |

OpenAI's [scheduled-task documentation](https://learn.chatgpt.com/docs/automations) distinguishes desktop tasks that use local projects from web tasks that use accessible context and connections. For a web task, put essential instructions in the saved prompt or an attached skill and ensure the repository remains accessible through the task's configured tools.

For the first scheduled run, reuse the tested stage sequence and archive its result. The schedule's timezone and the edition's reporting cutoff should be explicit. Record the repository revision used for a run when available, so prompt changes remain traceable.

## Authentication and API boundaries

Continuing in the existing connected host requires no new API keys. A separate runner does not inherit that host's Gamma authorization. Gamma's [MCP setup guide](https://developers.gamma.app/mcp/gamma-mcp-server.md) describes a custom client's own OAuth connection. OpenAI's documented [Codex GitHub Action](https://learn.chatgpt.com/docs/github-action) uses an OpenAI API key supplied to the workflow.

At packaging time, Gamma's public [agent-generation REST schema](https://developers.gamma.app/agent-gamma-5/create-agent-generation.md) lists `presentation`, `document`, `social` and `webpage`. HTML parity with the tested connector is unverified. This project therefore has no REST HTML adapter. A future Actions runner needs an independently tested authentication and output path before it can replace the current host.

Keep credentials in the runner's supported credential storage. Tracked project files contain prompts, configuration and non-secret run records, without account connection IDs, tokens, cookies or browser sessions.

## Completion and recovery

Use the dated edition record and run notes to resume work. Save a returned Gamma generation or edit ID promptly; poll the same operation until it completes or fails. A timeout does not establish failure, and a repeated submission can create a second paid job.

Archive the finished URL, source evidence, review notes and available output. Keep provider-reported tests distinct from independently observed behavior. Structural validation, factual review and rendered interaction checks are separate evidence; passing CI alone does not establish that the news is accurate or the hosted page works.

The December 25 pilot's independent review covered sources and generated code. Its hosted click-through review was limited by a separate browser sign-in. The archive retains that qualification.
