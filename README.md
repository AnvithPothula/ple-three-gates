# Three gates: a hermes harness with a deliverable guard

My entry to the Physical Engineering's Last Exam (PLE) harness competition, and the analysis behind its writeup.

**The harness** is the PLE kit's `hermes-opus` sample (hermes-agent v0.22.2) pointed at `google-cloud/gemini-4-neon`, plus one
addition in `serve.py`: a deliverable guard. It reads the deliverable path out of the task instruction, and when hermes stops it
checks that a file is there. If the agent wrote the file somewhere else during the run, the guard copies the newest same-name file
into place. If hermes crashes, the crash is caught, the guard still runs, and the harness reports `done`. Everything else
(`taskbridge.py`, `thinking_patch.py`, `task_env/`, the prompt and the budget) is byte-identical to the kit sample.

**`artifacts/`** comes from a dev-set run of this harness on `gpt-oss-120b`, a listed model, as the forum asked for committed
artifacts. They score near zero (filed on 13 of 24 graded tasks, mean 0.012); they show the harness runs end to end. `kit artifacts`
warns that `manifest.json` records no harness, because I ran the dev set from a folder that was not yet a git repository. The
harness that made them differs from this one only in `submission.yaml` (its `name`, its `model_api` and endpoint, and no `REASONING_EFFORT`);
`serve.py` is identical, and it runs gpt-oss at `medium` effort. No commit is recorded for that run.

The run was on November 26-27 (UTC), and Gemini 3 Flash judged the rubric tasks. Both used Kaggle's Model Proxy quota. On
December 21 Kaggle staff said that quota isn't meant for competition dev runs or judging. I've stopped using it.

The harness and graders ran in Docker on an Apple M4 Mac with 24 GB of memory, in a Linux VM with 4 CPUs, 12 GB of memory and a
90 GB disk. Five dev tasks have no folder because their container images ran out of disk while building, so the agent never
started: `backfeed-energization-reply`, `permission-to-operate-memo`, `pre-application-capacity-response`,
`solar-supplemental-review` and `solar-witness-test-package`. The kit scores them 0; the 0.012 mean covers the 24 graded tasks.

**`analysis/`** holds the writeup's numbers and figures. The harness never reads it. `analysis/reproduce.sh` rebuilds the funnel
table (`fig/funnel.json`) and all seven figures in a few seconds from the grader outputs in `analysis/repro/`, with no Docker.
A full regrade needs Docker and the kit: `eval/run.py --artifacts <entry> --tasks-dir <tasks>`.

## License

Apache 2.0 (`LICENSE`). The harness files are the kit's Apache-2.0 `hermes-opus` sample (Copyright 2026 Google LLC). I changed
`serve.py` (the deliverable guard, crash handling, and a `medium` reasoning effort for gpt-oss) and `submission.yaml` (name,
`model_api`, and `REASONING_EFFORT: "xhigh"`, Gemini 4 Neon's highest level).

## Harness internals (from the kit's hermes-opus sample)


For each task, `serve.py`:

1. Creates an isolated Hermes home directory containing `config.yaml` and the `task_env` plugin.
2. Starts a `taskbridge.Relay` so the `hermes` subprocess can communicate with the task container over local HTTP.
3. Runs `hermes chat --query-file <instruction> --format stream-json` with a `--run-budget` sized so that Hermes's wrap-up notice (sent at 80% of the budget, telling the model to stop verifying and deliver) arrives `BUDGET_MARGIN_SEC` before the task deadline.
4. Returns Hermes's final response as `final_message` and logs token usage.

The `task_env/` plugin implements a custom Hermes terminal backend that executes
every shell command inside the task container via the relay. Because Hermes runs
its file tools (`read_file`, `write_file`, `patch`, `search_files`) through
the terminal backend, file operations automatically target the task container
too. When a task provides MCP servers, `serve.py` registers their relay URLs
under `mcp_servers` in `config.yaml` so Hermes exposes their tools to the model.

Built-in Hermes toolsets that require internet access, a browser, a GUI desktop,
or human interaction (`web`, `browser`, `vision`, `image_gen`, `clarify`,
etc.) are disabled in `serve.py`.

Two Hermes behaviors are adjusted for the evaluation gateway, which Hermes
otherwise treats as a third-party endpoint:

- By default, Hermes strips Claude's prior thinking blocks whenever the base URL
  is not `api.anthropic.com`, forcing Claude to re-derive its reasoning on every
  turn. At build time, `install` runs `thinking_patch.py` to teach Hermes to
  preserve signed thinking blocks when `HERMES_NATIVE_THINKING_BASE_URL` matches
  `ANTHROPIC_BASE_URL` (the build fails if the patch does not apply cleanly).
- Hermes's Anthropic adapter blocks auxiliary calls to non-`api.anthropic.com`
  URLs, which would cause context-compression summarization to fail and drop
  middle turns. `serve.py` routes compression summaries through the
  OpenAI-compatible `MODEL_BASE_URL` instead (`auxiliary.compression` in
  `config.yaml`).

`serve.py` also sets a 1-hour request timeout and a 30-minute stream-idle
timeout in `config.yaml` and the `HERMES_*_TIMEOUT` environment variables so
long max-effort reasoning pauses are not cut short. It requests each model's
highest reasoning effort (`max` for Claude and GLM 5.2, `high` for other
models, and `xhigh` for Gemini 4 Neon through `REASONING_EFFORT` in `submission.yaml`; the model proxy strips `reasoning_effort` for models that do not
support it).

| File | Purpose |
|---|---|
| `submission.yaml` | Clones the pinned `hermes-agent` release (checking its commit), installs it into `/opt/harness/venv` with `uv`, patches it, and runs `serve.py` |
| `thinking_patch.py` | Install-time patch so Hermes sends Claude's earlier thinking back on the evaluation gateway |
| `serve.py` | Generates per-task Hermes config, launches `hermes`, and returns its final output |
| `task_env/` | Hermes terminal backend plugin that routes shell and file operations to the task container |
| `taskbridge.py` | Serve protocol and local HTTP relay (shared across Python samples) |

Note: `serve.py` needs only `websockets` (via `taskbridge.py`), which `hermes-agent`'s lockfile already installs. It writes `config.yaml` as JSON, which YAML parsers also read, because Hermes does not install PyYAML.

## Customizing

To switch models, change `model_api` in `submission.yaml` to any model in
`docs/models.md` in the PLE kit. `serve.py` routes Claude models
(`google-cloud/claude-*`, or `anthropic/<model>` in a local run with your own
`ANTHROPIC_API_KEY`) through Hermes's native Anthropic provider, and all other
models through its OpenAI-compatible provider using `MODEL_BASE_URL`.

In `serve.py`, you can also tune `MAX_TURNS` (maximum tool-calling turns,
500 by default as in Hermes, so the task's time limit ends a run),
`BUDGET_MARGIN_SEC` (how early before the task deadline Hermes is told to wrap
up), `AUX_TIMEOUT_SEC` (the timeout of the compressor's summary call),
`REQUEST_TIMEOUT_SEC` and `STREAM_IDLE_SEC` (the model calls' timeouts), and
`DISABLED_TOOLSETS`.
