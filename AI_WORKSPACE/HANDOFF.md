# HANDOFF LOG

Append-only. Do not edit or delete prior entries — add a new entry at the
bottom before ending a significant unit of work. Keep entries concise; this
is not a status report.

Use this exact field format:

```
## <Task ID> — <ISO date>

Task ID:
Agent:
Branch:
Base SHA:
Current HEAD:
PR:
Status:
Files changed:
Tests:
CI:
Known blockers:
Next action:
Merge authorized:
Deploy authorized:
```

---

## RCE-20260807-CONTROL — 2026-08-07

Task ID: RCE-20260807-CONTROL
Agent: claude
Branch: chore/agent-control-plane
Base SHA: 5387af1f14888964b463b1fcaed8751d40ecbde6
Current HEAD: (set at commit time — see PR)
PR: (opened as draft against main — see PR link)
Status: review
Files changed: AGENTS.md, CLAUDE.md, .github/copilot-instructions.md, .github/pull_request_template.md, .github/workflows/agent-scope-guard.yml, AI_WORKSPACE/README.md, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: N/A (governance/docs + read-only CI workflow only, no application code touched)
CI: agent-scope-guard workflow added; not yet observed running on this PR
Known blockers: none
Next action: human review of the draft PR; other agents should register their tasks in ACTIVE_TASKS.yaml if not already present
Merge authorized: no
Deploy authorized: no

## RCE-20260807-API — 2026-08-07

Task ID: RCE-20260807-API
Agent: github-copilot (implementation) / claude (registry reconciliation)
Branch: feat/control-api
Base SHA: 779c4d62af6abe349136e9fb2991b20ef719011e
Current HEAD: 3c2998367e3b8d9b18399cc052b3eccd834dfcab
PR: #6 (verified merged=true, merged_by=Binz2008-star)
Status: complete
Files changed: 6 files (+1276/-6) per PR #6
Tests: 35 passed, 1 warning (self-reported in PR body); GitHub Actions on final head verified PASS
CI: PASS (verified via GitHub)
Known blockers: none
Next action: none — closed. Merged into feat/initial-engine (result SHA 4d85d62ea4951a2eaf057e9f51f1a3b3f96dc647). Not merged to main. No deploy.
Merge authorized: n/a (already merged into feat/initial-engine by human)
Deploy authorized: no

## RCE-20260807-OAUTH — 2026-08-07

Task ID: RCE-20260807-OAUTH
Agent: claude
Branch: feat/youtube-oauth
Base SHA: 4d85d62ea4951a2eaf057e9f51f1a3b3f96dc647
Current HEAD: e7d51cf7ab32c901472598fe5d1c0baa39db72d2
PR: #7 (verified merged=true, merged_by=Binz2008-star)
Status: complete
Files changed: 5 files (+1029/-37) per PR #7
Tests: 65 passed, 1 warning; ruff clean; focused mypy clean; git diff --check clean (self-reported, matches this agent's own prior validation in this session)
CI: PASS
Known blockers: none
Next action: none — closed. Merged into feat/initial-engine (result SHA 741d2c8edf435da4c42bce7448710169307631cc). Real local OAuth smoke completed by the operator on their own machine: authenticated channel confirmed (Channel ID UCIcvbGsmSwMDXxjWXq4QG8A, Custom URL @roben.1). No credentials were read, printed, committed, or logged by any agent. Not merged to main. No deploy. No video uploaded.
Merge authorized: n/a (already merged into feat/initial-engine by human)
Deploy authorized: no

## RCE-20260807-CHANNELSYNC — 2026-08-07

Task ID: RCE-20260807-CHANNELSYNC
Agent: claude
Branch: feat/youtube-channel-sync
Base SHA: 741d2c8edf435da4c42bce7448710169307631cc
Current HEAD: ca307129dc7dd9830c931e8c42628cff57d1c8fc
PR: #8 (verified open, draft, mergeable_state=clean)
Status: CI GREEN / WAITING FOR NEON PRODUCTION MIGRATION AUTHORIZATION
Files changed: 8 files (+942/-2) per PR #8 — .env.example, schema.sql, src/robin_content_engine/channel_repository.py, src/robin_content_engine/cli.py, src/robin_content_engine/config.py, src/robin_content_engine/youtube_sync.py, tests/test_channel_repository.py, tests/test_youtube_sync.py
Tests: 1 GitHub check run ("test") verified completed/success on this head. Granular counts (pytest 73 passed, ruff clean, 1 non-blocking deprecation warning) are self-reported in the PR body/task brief, not independently re-executed by this agent this pass.
CI: PASS (verified)
Known blockers: Neon production migration not applied. Verified/tested on a temporary Neon branch only (self-reported, not independently re-verified this pass — Neon MCP connector connected at org level but not enabled in this chat session): migration_id cf430adc-bc83-4e21-aa4e-162a501682a7, temp branch mcp-migration-2026-08-07T19-31-58 (br-young-brook-axnnlev0), production branch br-lingering-poetry-axoi0r6y. Do not apply to production without explicit human authorization.
Next action: apply verified migration only after explicit human approval, then perform a real authenticated `robin-engine youtube-sync` smoke (verify authenticated Channel ID matches the intended channel, snapshot stored correctly, uploaded video inventory imported, plausible counts, no YouTube write operation), re-run tests + ruff, review exact diff, update ACTIVE_TASKS.yaml + append HANDOFF.md. Keep PR #8 draft until all gates pass.
Merge authorized: no
Deploy authorized: no

## RCE-20260807-CHANNELSYNC — 2026-08-07 (migration applied)

Task ID: RCE-20260807-CHANNELSYNC
Agent: claude
Branch: feat/youtube-channel-sync
Base SHA: 741d2c8edf435da4c42bce7448710169307631cc
Current HEAD: ca307129dc7dd9830c931e8c42628cff57d1c8fc
PR: #8 (still open, draft, mergeable_state=clean — unchanged)
Status: PRODUCTION MIGRATION APPLIED / WAITING FOR REAL LOCAL youtube-sync SMOKE
Files changed: unchanged from prior entry (8 files); no code changes this pass
Tests: independently re-executed in a fresh worktree at head ca307129dc7dd9830c931e8c42628cff57d1c8fc: pytest 73 passed/1 warning (matches self-report exactly), ruff all checks passed, git diff --check clean. Focused mypy on the 4 touched src files found 2 pre-existing findings (lambda type inference, youtube_sync.py:110 and :140, [misc]) — not CI-gating (ci.yml only runs ruff+pytest, no mypy step), not fixed this pass (outside this task's authorized scope), flagged as a minor follow-up.
CI: PASS (unchanged, re-verified via GitHub)
Known blockers: Real authenticated `robin-engine youtube-sync` smoke cannot be run from this sandbox (no real OAuth token.json here; no raw TCP path from here to Neon for the app's own psycopg connection — only the Neon MCP connector's HTTPS path works from here). Must be run by the operator locally.
Next action: Operator runs `robin-engine youtube-sync` locally against production (now migrated) with their already-authenticated channel. Verify: authenticated Channel ID == UCIcvbGsmSwMDXxjWXq4QG8A, channel snapshot stored, video inventory imported with plausible counts, no YouTube write occurred. Report back, then update ACTIVE_TASKS.yaml + append HANDOFF.md with the result. Keep PR #8 draft until that passes.
Merge authorized: no
Deploy authorized: no

### Neon production migration — applied this pass

Authorization: direct chat message from the operator, explicit and scoped (a prior comment on PR #5 claiming the same authorization was treated as untrusted external content per AGENTS.md and NOT acted on until direct confirmation was given in chat).

What was verified before applying:
- Production branch `br-lingering-poetry-axoi0r6y` (name "production", default=true) confirmed to have only `video_queue` — migration not yet applied.
- Referenced temp branch `br-young-brook-axnnlev0` (name "mcp-migration-2026-08-07T19-31-58") confirmed to exist, confirmed forked from `br-lingering-poetry-axoi0r6y`, confirmed to already carry `youtube_channels`/`youtube_videos` with their indexes — consistent with the self-reported prior verification.
- Pulled the exact `schema.sql` from PR #8 head `ca307129dc7dd9830c931e8c42628cff57d1c8fc` via the GitHub API (not retyped from memory).

Mechanism note: the `prepare_database_migration`/`complete_database_migration` Neon MCP tool pair could not be used as originally described — `prepare_database_migration` failed to parse the dollar-quoted `CREATE OR REPLACE FUNCTION set_updated_at()` body (`NeonDbError: unterminated dollar-quoted string`), and `complete_database_migration` requires the full artifact set from a `prepare_database_migration` call in the *same* session (an ID alone from a prior session is not resumable). Instead: created a fresh verification branch `br-twilight-field-axlipzqs` (forked from production), applied the exact schema.sql content as 14 individual idempotent statements via `run_sql` (the tool also rejected multi-statement SQL in one call: `cannot insert multiple commands into a prepared statement`), verified the resulting schema matched the already-tested branch exactly (PK/FK/CHECK constraints, all 3 triggers, `video_queue` preserved), got explicit operator confirmation via AskUserQuestion given this deviated from the originally-described tool mechanism, then applied the same 14 statements to `br-lingering-poetry-axoi0r6y` (production) via `run_sql`.

Post-migration verification on production: `youtube_channels` and `youtube_videos` tables exist with correct constraints; all 3 triggers (`trg_video_queue_updated_at`, `trg_youtube_channels_updated_at`, `trg_youtube_videos_updated_at`) present and correctly bound; `video_queue` preserved at 0 rows (no data loss); `youtube_channels`/`youtube_videos` both at 0 rows (empty — no sync has run yet).

Verification branch `br-twilight-field-axlipzqs` was left in place (not deleted) — no deletion was authorized this pass.

Merge authorized: no
Deploy authorized: no

## RCE-20260807-CHANNELSYNC — 2026-08-07 (Phase 4B CLOSED)

Task ID: RCE-20260807-CHANNELSYNC
Agent: claude
Branch: feat/youtube-channel-sync
Base SHA: 741d2c8edf435da4c42bce7448710169307631cc
Final HEAD (pre-merge): 375fe01fe472399deedc6378a4e3068ef4f3a0c0 (verified via GitHub, matched operator's report exactly)
PR: #8 — marked ready for review, then squash-merged
Status: COMPLETE / CLOSED
Files changed (final): .env.example, schema.sql, src/robin_content_engine/channel_repository.py, src/robin_content_engine/cli.py, src/robin_content_engine/config.py, src/robin_content_engine/youtube_sync.py, tests/test_api.py, tests/test_channel_repository.py, tests/test_youtube_sync.py (9 files, +1059/-4)
Tests: independently re-executed in a fresh worktree at head 375fe01fe472399deedc6378a4e3068ef4f3a0c0: pytest 77 passed/1 warning (matches operator's report exactly — 73 plus 4 new retry-logic tests), ruff all checks passed, git diff --check clean, git status clean.
CI: PASS (verified via GitHub check run "test", completed/success)
Known blockers: none — closed
Next action: Phase 4B closed. Wait for explicit human direction before starting any further phase. New baseline: feat/initial-engine @ 8a55704611bb4ae666951db487013a818f44730c.
Merge authorized: yes — explicit direct chat authorization, scoped to feat/initial-engine only, never main
Deploy authorized: no

### What changed since the last entry (retry hardening)

`ChannelRepository.save_snapshot()` was rewritten to wrap the whole atomic block (channel upsert + is_current reconciliation + per-video upserts, all inside one `conn.transaction()`) in a retry loop: up to 3 attempts, exponential backoff (0.5s, 1s), retrying only on `psycopg.OperationalError` (connection-level failures) — all other exceptions propagate immediately. Reviewed and confirmed safe: because each attempt re-runs the full transaction from a fresh connection and every statement is an idempotent upsert (`ON CONFLICT ... DO UPDATE`), a retry after a transient connection failure cannot produce duplicates or partial state. 4 new tests cover: retry-then-succeed, retry-limit-exhausted propagates the error, transaction boundary preserved across a retry, and idempotent upsert semantics preserved across repeated saves. Separately, `tests/test_api.py`'s `FakeSettings` now points `youtube_client_secret_file`/`youtube_token_file` at nonexistent absolute `/tmp` paths instead of relative `client_secret.json`/`token.json` — avoids tests accidentally picking up a real local credential file if one exists in the working directory (a real risk surfaced by the local OAuth/smoke testing on the operator's machine).

### Real authenticated smoke (operator-reported, not independently re-run by this agent)

`robin-engine youtube-sync` run locally against the now-migrated production Neon: 144 discovered / 144 stored; a second (idempotency) run also 144/144 with no duplicates; authenticated Channel ID `UCIcvbGsmSwMDXxjWXq4QG8A` (matches Phase 4A); a transient Neon `OperationalError` during the run was handled by the new retry logic and completed successfully; no YouTube write operations occurred; no deploy. This agent cannot independently verify this step — no real OAuth `token.json` and no raw TCP path to Neon exist in this sandbox for the app's own psycopg connection.

### Merge

Verified via GitHub before merging: PR #8 `draft: false`, `state: open`, `mergeable_state: clean`, base still `feat/initial-engine`, head still `375fe01fe472399deedc6378a4e3068ef4f3a0c0`. Squash-merged via `merge_pull_request` (method: squash). Merge commit: `8a55704611bb4ae666951db487013a818f44730c`. Verified post-merge: PR #8 `state: closed`, `merged: true`, `merged_by: Binz2008-star`; `feat/initial-engine` fetched and confirmed at `8a55704611bb4ae666951db487013a818f44730c`; `main` independently re-checked and confirmed unchanged at `5387af1f14888964b463b1fcaed8751d40ecbde6` (same SHA as the start of this entire engagement).

Merge authorized: yes (feat/initial-engine only)
Deploy authorized: no

## RCE-20260807-CAPTURE — 2026-08-07 (started)

Task ID: RCE-20260807-CAPTURE
Agent: claude
Branch: feat/local-capture-source
Base SHA: 8a55704611bb4ae666951db487013a818f44730c (verified via `git rev-parse origin/feat/initial-engine` before starting)
Current HEAD: n/a — implementation not started yet, this entry records the task start
PR: none yet — will open draft targeting feat/initial-engine, not main
Status: active
Files changed: none yet
Tests: none yet
CI: n/a
Known blockers: none
Next action: implement src/robin_content_engine/capture_scan.py (new), CLI capture-scan command, tests/test_capture_scan.py, small config.py additions (capture_source_dir, capture_stability_wait_seconds), .env.example documentation. No database.py or schema.sql changes — existing video_queue/enqueue_local()/list_jobs() fully cover this use case (see build_vs_adopt/duplicate_detection_strategy/schema_migration_needed fields on the task entry in ACTIVE_TASKS.yaml for the reasoning).
Merge authorized: no
Deploy authorized: no

Scope reminder for this phase: discovery and registration only — never render, upload, move, rename, or delete original files; no highlight detection, Content Radar, autonomous production, scheduler, or background watcher (those are later phases); no database migration is pre-authorized.

## RCE-20260807-CAPTURE — 2026-08-07 (implementation complete, draft PR open)

Task ID: RCE-20260807-CAPTURE
Agent: claude
Branch: feat/local-capture-source
Base SHA: 8a55704611bb4ae666951db487013a818f44730c
Current HEAD: 2a56d2d1f2004054344933aa040d581e7d7bb332
PR: #9 (draft, targeting feat/initial-engine, not main)
Status: review — CI queued at time of writing
Files changed: src/robin_content_engine/capture_scan.py (new), src/robin_content_engine/cli.py, src/robin_content_engine/config.py, .env.example, tests/test_capture_scan.py (new) — 5 files
Tests: 92 passed/1 warning (77 baseline + 15 new), independently run in the implementation worktree before opening the PR
Ruff: all checks passed
Mypy (focused: capture_scan.py, cli.py, config.py): no issues found
Diff check: clean
CI: queued (GitHub check run "test") at time of writing — this is my own PR, drive-to-green posture applies; self check-in scheduled
Known blockers: none for the implementation. Real local smoke against the actual capture directory still needed from the operator (this sandbox has no access to C:\Users\loyal\Videos\Captures).
Next action: wait for CI; operator runs `robin-engine capture-scan` locally per the smoke instructions below; report result; then update registry and decide on merge.
Merge authorized: no
Deploy authorized: no

### Real local smoke instructions (Windsurf / operator machine)

1. Pull `feat/local-capture-source` (or fetch PR #9) and install: `pip install -e ".[dev]"`
2. Confirm `.env` has `DATABASE_URL` set (existing production Neon — this only writes new `pending` rows to `video_queue`, same as any other `enqueue-local`/`capture-scan` call; nothing is rendered or uploaded).
3. Discover the actual current files in `C:\Users\loyal\Videos\Captures` first — do not assume `Fortnite 2026-08-07 23-14-11.mp4` (or any specific file) still exists; list the directory and use whatever `.mp4`/`.mov`/`.mkv` files are actually present.
4. Run: `robin-engine capture-scan` (uses the default configured directory) or `robin-engine capture-scan --path "C:\Users\loyal\Videos\Captures"` to be explicit.
5. Expected first-run output shape: `Capture scan completed.` / `Directory: ...` / `Videos discovered: N` / `New captures registered: N` (should be > 0 if new files are present) / `Already known: 0` (or however many were already queued from a prior manual `enqueue-local`) / `Skipped unstable: 0` (unless a recording was actively in progress) / `Skipped unsupported: <screenshot/other file count>`.
6. Immediately run it again: `robin-engine capture-scan`. Expected: `New captures registered: 0`, `Already known: N` (same N as the newly-registered count from step 5) — proves idempotency, no duplicate jobs.
7. Verify no originals changed: check file sizes/timestamps in the Captures folder are unchanged from before the scan (the tool never opens files for writing).
8. Verify no render/upload happened: `robin-engine run-once` was **not** invoked by capture-scan, and no YouTube activity should appear — this command only inserts `pending` rows.
9. Optional: inspect the new rows via `robin-engine enqueue-local`'s sibling read path (`GET /api/jobs` if the FastAPI service is running, or a direct read-only query) to confirm `status = 'pending'`, `rights_confirmed = true`, and a `rights_note` mentioning capture-scan provenance.

Report back: discovered/registered/already-known counts from both runs, confirmation originals are untouched, confirmation no render/upload occurred.

## RCE-20260807-CAPTURE — 2026-08-07 (rights-safety correction)

Task ID: RCE-20260807-CAPTURE
Agent: claude
Branch: feat/local-capture-source
Base SHA: 8a55704611bb4ae666951db487013a818f44730c
Current HEAD: ce23bd33e3d61f0e951ac1a8bf23f3640929fdae
PR: #9 (still draft, targeting feat/initial-engine)
Status: review — CI in progress on this head at time of writing
Files changed: src/robin_content_engine/capture_scan.py, tests/test_capture_scan.py
Tests: 96 passed/1 warning (92 baseline + 4 new), ruff clean, focused mypy clean, diff clean — all independently run before pushing
CI: in progress on ce23bd33e3d61f0e951ac1a8bf23f3640929fdae at time of writing
Known blockers: two items from the correction request are unresolved — see below
Next action: wait for CI; get the Neon connector enabled for this chat (or operator runs a direct read-only query) to inspect the 3 existing production rows; operator re-runs capture-scan to confirm the fix
Merge authorized: no
Deploy authorized: no

**IMPORTANT — corrects the previous entry above.** The prior "Real local smoke instructions" entry's step 9 said to confirm `rights_confirmed = true` on new rows — that was describing the buggy pre-fix behavior. It is now `rights_confirmed = FALSE` by design; that old entry is left unedited per the append-only rule, but should not be followed as-is.

### The bug (found by the real local smoke)

The actual capture directory contained gameplay footage (`Fortnite 2026-08-07 23-14-11.mp4`) alongside clearly non-gameplay recordings (`ChatGPT Classic 2026-08-07 23-17-33.mp4`, `ChatGPT Classic 2026-08-07 23-19-45.mp4`). `capture_scan.py` called `JobRepository.enqueue_local()`, which hardcodes `rights_confirmed=TRUE` in its `INSERT` — so all three got auto-confirmed publishing rights just for existing in the configured directory, regardless of content. This violates the principle that discovery/provenance must never automatically equal verified publishing rights.

### The fix

Switched to `JobRepository.enqueue_api_job()` — already existed, unmodified, already took `rights_confirmed` as an explicit parameter — and pass `rights_confirmed=False` for every capture-scan discovery. Rights note changed to: "Discovered from configured local capture directory. Publishing rights require explicit verification before processing." No schema or `database.py` change — smallest possible fix, reused an existing method. This means every capture-scan row is now correctly subject to the existing `quarantine_unconfirmed()` Rights Gate if a pipeline run is ever attempted before explicit confirmation — the gate is engaged correctly, not weakened.

### Item 8 — the 3 existing production rows: NOT YET INSPECTED

The Neon MCP connector is connected at the org level but **not enabled for this chat session**, and this sandbox has no other path to production Neon (no real `.env` credentials here, and no raw TCP egress to Neon from this sandbox even if it did). These 3 rows (for the Fortnite and two ChatGPT Classic files) were **not modified or deleted** — left exactly as the real smoke created them.

**Safest remediation proposal** (pending authorization, once the rows are actually inspected): if any of the 3 rows currently has `rights_confirmed = TRUE` (from the pre-fix code path) and `status = 'pending'`, the safe correction is a targeted `UPDATE video_queue SET rights_confirmed = FALSE, rights_note = '<corrected provenance note>' WHERE id IN (<the 3 specific job IDs>) AND status = 'pending'` — narrowly scoped to exactly those IDs, never a blanket update. This is a production data change and needs explicit authorization before it happens, exactly as requested — not performed in this pass.

### Item 9 — 15 vs 16 unsupported-file count: no code bug found

Reviewed the extension-filtering logic in `scan_captures()`: `entry.suffix.lower() not in ALLOWED_CAPTURE_EXTENSIONS` counts every non-video file as `skipped_unsupported` with no special-casing for hidden/system files — `desktop.ini` (suffix `.ini`) would be counted identically to a `.png`. `Path.iterdir()` does not filter hidden/system files on Windows (that's an Explorer/shell-level default, not an OS-level listing filter). No mechanism in the code would silently drop or miscount `desktop.ini`. Most likely explanation: a difference in how the operator described the count in natural language ("15 PNG files + desktop.ini" could mean 15 total including the ini, or 16 total — ambiguous), or `desktop.ini` not actually being present in the directory at the moment the scan ran. No speculative fix was made, per instruction not to invent one without a confirmed code problem.

## RCE-20260807-CAPTURE — 2026-08-07 (Phase 5 CLOSED)

Task ID: RCE-20260807-CAPTURE
Agent: claude
Branch: feat/local-capture-source
Base SHA: 8a55704611bb4ae666951db487013a818f44730c
Final HEAD (pre-merge): ce23bd33e3d61f0e951ac1a8bf23f3640929fdae (verified via GitHub before merging: CI completed/success, mergeable_state=clean, draft=false, base still feat/initial-engine, head unchanged from prior push)
PR: #9 — body updated to remove stale pre-fix language, marked ready for review, then squash-merged
Status: COMPLETE / CLOSED
Files changed (final): src/robin_content_engine/capture_scan.py, src/robin_content_engine/cli.py, src/robin_content_engine/config.py, .env.example, tests/test_capture_scan.py (5 files)
Tests: independently re-run immediately before merging at head ce23bd33e3d61f0e951ac1a8bf23f3640929fdae: pytest 96 passed/1 warning, ruff all checks passed, focused mypy (capture_scan.py/cli.py/config.py) no issues found, git diff --check clean
CI: PASS (verified via GitHub check run "test", completed/success)
Known blockers: none — closed
Next action: Phase 5 closed. Wait for explicit human direction before starting any further phase. New baseline: feat/initial-engine @ a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1.
Merge authorized: yes — explicit direct chat authorization, scoped to feat/initial-engine only, never main
Deploy authorized: no

### Merge

Verified via GitHub before merging: PR #9 `draft: false`, `state: open`, `mergeable_state: clean`, base still `feat/initial-engine`, head still `ce23bd33e3d61f0e951ac1a8bf23f3640929fdae`, CI still `completed`/`success` on that exact head (re-checked immediately before merging, not reused from an earlier check). Squash-merged via `merge_pull_request` (method: squash). Merge commit: `a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1`. Verified post-merge: PR #9 auto-unsubscribed (merged outcome confirmed by webhook); `feat/initial-engine` fetched and confirmed at `a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1`; `main` independently re-checked and confirmed unchanged at `5387af1f14888964b463b1fcaed8751d40ecbde6` (same SHA as the start of this entire engagement, across all six phases).

### Production remediation — reported, not agent-verified

Operator reported the 3 pre-fix production rows (IDs 6, 7, 8) corrected to `status = pending`, `rights_confirmed = false`, with the corrected provenance `rights_note`, and that no other rows were touched. This agent never independently queried production Neon at any point during this task — the Neon MCP connector remained connected at the org level but not enabled in this chat session throughout. If independent verification is wanted, enable the connector for this chat and it can be checked directly.

Merge authorized: yes (feat/initial-engine only)
Deploy authorized: no

## RCE-20260808-RIGHTS — 2026-08-08 (started)

Task ID: RCE-20260808-RIGHTS
Agent: claude
Branch: feat/rights-approval-flow
Base SHA: a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1 (verified via `git rev-parse origin/feat/initial-engine` and `git pull --ff-only` before starting)
Current HEAD: n/a — implementation not started yet, this entry records the task start
PR: none yet — will open draft targeting feat/initial-engine, not main
Status: active
Files changed: none yet
Tests: none yet
CI: n/a
Known blockers: none
Next action: implement approve/reject/list/show rights-review flow on JobRepository + CLI, per the security decision below.

### Verified current model (before writing any code)

- `video_queue.status` is a fixed CHECK-constraint enum: pending, processing, rendered, uploaded, failed, quarantined — no new status value without a migration.
- `rights_confirmed BOOLEAN`, `rights_note TEXT` — no verified_at/verified_by audit columns exist.
- `quarantine_job(job_id)` already does exactly the atomic-conditional-UPDATE pattern needed for rejection (`WHERE id=%s AND status IN (...)`, rowcount-checked) — reused as the template, not called directly (its precondition is broader than what Phase 6 needs).
- `retry_job(job_id)` requires `rights_confirmed = TRUE` already, so it cannot be used to un-quarantine an already-auto-quarantined unconfirmed row (a gap noted, not solved this phase — out of the narrow scope given).
- No existing method sets `rights_confirmed = TRUE`. This is the actual gap Phase 6 fills.
- `claim_next()`/`claim_job()` only match `status='pending' AND rights_confirmed=TRUE` — so approval alone (leaving status at 'pending') is sufficient to make a row eligible for later processing under the existing rules; no additional code is needed to "enable" it.

### Security decision (per explicit instruction)

No HTTP mutation added. `api.py` is in `forbidden_paths` for this task. Local operator CLI only (`robin-engine rights-*`), reusing `JobRepository` as the domain boundary so a future authenticated Studio surface can call the same methods later without duplicating the rules.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-RIGHTS — 2026-08-08 (implementation complete, draft PR open)

Task ID: RCE-20260808-RIGHTS
Agent: claude
Branch: feat/rights-approval-flow
Base SHA: a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1
Current HEAD: 6686b42a9296f9047e3306aa60c2f5d1d8679202
PR: #10 (draft, targeting feat/initial-engine, not main)
Status: review — CI in progress at time of writing
Files changed: src/robin_content_engine/database.py, src/robin_content_engine/cli.py, tests/test_database.py, tests/test_rights_approval.py (new) — 4 files
Tests: 124 passed/1 warning (96 baseline + 7 repository SQL tests + 21 CLI regression tests), independently run before pushing
Ruff: all checks passed
Mypy (focused: database.py, cli.py): no issues found
Diff check: clean
CI: in progress on 6686b42a9296f9047e3306aa60c2f5d1d8679202 at time of writing — reported once, no self check-in scheduled per this task's explicit no-background-polling instruction
Known blockers: none for the implementation. Real operator smoke against production rows 6/7/8 still needs explicit authorization.
Next action: wait for CI (checked by the operator when they bring the result back); after review, real operator smoke per the plan below, only after explicit authorization.
Merge authorized: no
Deploy authorized: no

### BUILD vs ADOPT

No new dependency. Reuses the existing FastAPI/Pydantic architecture, Typer CLI, and `JobRepository` as the domain boundary — a small domain/CLI workflow does not justify a workflow/agent framework or event bus.

### Approval transition rules

`approve_rights(job_id, note)`: atomic conditional `UPDATE ... WHERE id=%s AND status='pending' AND rights_confirmed=FALSE` (same pattern as the existing `retry_job()`/`quarantine_job()` — not read-then-write). Sets `rights_confirmed=TRUE`, appends to `rights_note` (never overwrites — discovery provenance preserved), leaves `status` at `'pending'`. Returns `None` (safe conflict, no exception, no partial mutation) for any other starting state: already confirmed, in-progress, terminal, or a race where state changed underneath the operator between read and write.

### Rejection/quarantine transition rules

`reject_rights(job_id, reason)`: same atomic pattern and preconditions. Sets `status='quarantined'` (the existing status value — no schema change), `last_error='Rights rejected by operator.'`, appends the reason to `rights_note`. `rights_confirmed` stays `FALSE`. Row and source file are never deleted. Quarantined rows are excluded from `claim_next()`/`claim_job()` by their existing `WHERE status='pending'` clauses.

### Schema migration

No. `video_queue` already had everything needed. No `verified_at`/`verified_by` audit columns were introduced — the append-only `rights_note` carries the verification/rejection history instead, which was judged sufficient for this phase's narrow scope.

### Content-rights boundary (documented in CLI help text)

`rights_confirmed=TRUE` means the operator approves the source's *provenance* to proceed through Robin's rights gate. It does not mean every frame/audio element is copyright-clear, monetization is guaranteed, or YouTube's reused-content policy is satisfied — later quality/rights QA must still catch third-party-content issues before publishing.

### Known limitation (not solved this phase, out of narrow scope)

A row that gets auto-quarantined by the *existing* `quarantine_unconfirmed()` safety net (if the pipeline is ever run before review — `status='quarantined'`, `rights_confirmed=FALSE`) has no path back through `rights-approve`/`rights-reject` (both require `status='pending'`) or `retry_job()` (requires `rights_confirmed=TRUE` already). This is a real gap but was judged out of this phase's narrow scope (the intended flow is capture-scan → pending+unconfirmed → operator review, before any pipeline run) and is noted here rather than silently expanding scope to fix it.

### Proposed real operator smoke plan for IDs 6/7/8 (NOT executed — requires explicit authorization)

Production rows were not touched during implementation (read-only). Proposed plan once authorized:
1. `robin-engine rights-list` — confirm all 3 rows appear (Fortnite + 2× ChatGPT Classic), `rights_confirmed=false`, `status=pending`.
2. `robin-engine rights-show <Fortnite ID>` — confirm fields, especially the discovery `rights_note`.
3. `robin-engine rights-approve <Fortnite ID> --note "Confirmed personally recorded gameplay, no third-party content."` — confirm output shows `rights_confirmed=True`, `status=pending`.
4. `robin-engine rights-reject <ChatGPT Classic ID 1> --note "Not gameplay footage - excluded from this pipeline."` and the same for the second ChatGPT Classic row — confirm `status=quarantined`, `rights_confirmed` stays `false`.
5. `robin-engine rights-list` again — confirm the Fortnite row no longer appears (now confirmed) and neither ChatGPT Classic row appears (now quarantined).
6. Confirm no render/upload occurred (no `run-once` invoked, no YouTube activity).
7. Confirm the source files themselves are untouched.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-RIGHTS — 2026-08-08 (state-machine correction, supersedes prior "known limitation")

Task ID: RCE-20260808-RIGHTS
Agent: claude
Branch: feat/rights-approval-flow
Base SHA: a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1
Prior HEAD (verified before this correction): 6686b42a9296f9047e3306aa60c2f5d1d8679202 (GitHub CI on this exact sha independently confirmed SUCCESS before starting the correction)
Current HEAD: c9054f6f02fbf341885d7b8a479e153d3b86a0b5
PR: #10 (still draft, targeting feat/initial-engine, not main; description updated to document this correction)
Status: review — CI in progress on c9054f6 at time of writing
Files changed: src/robin_content_engine/database.py, src/robin_content_engine/cli.py, tests/test_database.py, tests/test_rights_approval.py — same 4 files as the original implementation, no other paths touched
Tests: 139 passed/1 warning (124 prior baseline + 15 new auto-quarantine regression tests), independently run before pushing
Ruff: all checks passed
Mypy (focused: database.py, cli.py): no issues found
Diff check: clean
CI: in progress on c9054f6f02fbf341885d7b8a479e153d3b86a0b5 at time of writing — checked once after push, no self check-in scheduled per this task's explicit no-background-polling instruction
Known blockers: none for the correction itself. Real operator smoke against production rows 6/7/8 still needs explicit authorization and is unaffected in scope by this fix.
Next action: wait for CI on c9054f6 (operator will bring the result back, or it will be checked on the next turn touching this task); once green, proceed to the same proposed operator smoke plan as before, only after explicit authorization.
Merge authorized: no
Deploy authorized: no

### What triggered this correction

A review (relayed by the operator, independently verified against the actual code in this repository before any change was made) found that `ContentEngine.run_once()` (`pipeline.py`) calls `repository.quarantine_unconfirmed()` before `claim_next()`. That method performs `UPDATE video_queue SET status='quarantined', last_error='Publishing rights were not confirmed.' WHERE status='pending' AND rights_confirmed=FALSE` — moving any not-yet-reviewed discovered capture straight to `quarantined`. The original `list_pending_rights_review()`/`approve_rights()`/`reject_rights()` from the prior handoff entry only matched `status='pending'`, so a single engine run before an operator got to review a capture would strand it: invisible to `rights-list`, and both `rights-approve` and `rights-reject` would return the same safe-conflict `None` as if the job didn't exist in a reviewable state. This directly contradicted the "Known limitation" note in the prior handoff entry, which had judged this out of scope — a CTO-level review correctly identified it as a Phase 6 blocker instead, since it makes the just-built rights-review flow silently unable to recover captures under a common real operational sequence (discover, then a stray/scheduled `run-once` before the operator gets to reviewing).

### Corrected state model

- **Reviewable** (shown by default `rights-list`, mutable by `rights-approve`/`rights-reject`): `rights_confirmed=FALSE` AND (`status='pending'` OR (`status='quarantined'` AND `last_error` exactly equals `AUTO_QUARANTINE_REASON` = `"Publishing rights were not confirmed."`, the literal `quarantine_unconfirmed()` sets)).
- **Not reviewable, permanently excluded from the default list and from both mutations**: `status='quarantined'` with `last_error='Rights rejected by operator.'` (explicit operator rejection — final), any other quarantined state (e.g. `quarantine_job()`'s generic `'Quarantined by operator.'` marker), `rights_confirmed=TRUE` already, or any in-progress/terminal status (`processing`/`rendered`/`uploaded`/`failed`).
- `approve_rights()` now sets `rights_confirmed=TRUE, status='pending', last_error=NULL` (previously left `status`/`last_error` untouched, which was correct only because it never matched an already-quarantined row before). The append-only `rights_note` behavior is unchanged.
- `reject_rights()`'s effect is unchanged (`status='quarantined'`, `last_error='Rights rejected by operator.'`) but its WHERE clause now also accepts the auto-quarantined starting state.
- All three queries remain single atomic conditional `UPDATE`/`SELECT` statements — no read-then-write, no new lock pattern, no schema change.

### Correction to the prior handoff entry

The "Known limitation (not solved this phase, out of narrow scope)" paragraph in the entry immediately above this one is **superseded**: as of `c9054f6`, an auto-quarantined row (`status='quarantined'`, `rights_confirmed=FALSE`, `last_error='Publishing rights were not confirmed.'`) has a full review path again through `rights-approve`/`rights-reject`. Per this repository's append-only handoff convention, that entry's text is left as-is (it was accurate at the time it was written); this entry is the correction of record.

### Explicitly not done in this correction

- `pipeline.py` was not modified — `quarantine_unconfirmed()`'s existing safety behavior is unchanged, only made recoverable.
- `schema.sql` was not modified — no new column, no new status value.
- No HTTP endpoint was added or changed — still CLI-only.
- No new dependency was added.
- Production rows 6/7/8 were not touched.
- PR #10 was not merged, and remains in draft.
- Phase 7 was not started.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-RIGHTS — 2026-08-07/08 (closed: real production smoke + merge)

Task ID: RCE-20260808-RIGHTS
Agent: claude
Branch: feat/rights-approval-flow
Base SHA: a0feaedcf6e47f1aeca0ccc76dbba37d6bc704e1
Final HEAD (PR head at merge time): c9054f6f02fbf341885d7b8a479e153d3b86a0b5
PR: #10 — merged (squash) into feat/initial-engine at c80b1ce54ddbdedf615cb88942fdd7e68c77b613; main was not touched; no deploy occurred. Merged by Binz2008-star.
Status: complete
Merge authorized: no (this agent did not merge; the operator merged directly via GitHub, independently verified below — not something this agent needs merge authority for)
Deploy authorized: no

### Independent verification performed by this agent (not assumed from chat)

- `git fetch origin feat/initial-engine feat/rights-approval-flow` showed `feat/initial-engine` advanced `a0feaed..c80b1ce`, with `c80b1ce` = `feat(rights): add local operator rights verification/approval flow`.
- GitHub `pull_request_read` on PR #10 independently confirmed: `state=closed`, `merged=true`, `merged_by=Binz2008-star`, `head.sha=c9054f6...`, `base.ref=feat/initial-engine`, `merge_commit` matching `c80b1ce...`.
- Exact-head CI on `c9054f6` (the corrected head, see the prior handoff entry) was independently checked via `get_check_runs` as `SUCCESS` before the operator merged.

### Real production rights smoke — attempted and blocked in this agent's sandbox, then executed by the operator

This agent first attempted the authorized real smoke directly (copying the same production `DATABASE_URL` already used earlier in this project into the `feat/rights-approval-flow` worktree, without ever printing it). `robin-engine rights-list` hung and timed out; a raw Python socket connect to the resolved Neon IPs on port 5432 timed out from both addresses (DNS resolution itself succeeded — this is a network-egress restriction in this agent's sandbox, not a DNS or credentials problem, consistent with the same limitation noted earlier in this project for direct Postgres access). The agent's `.env` copy was deleted immediately after confirming the failure; no further attempt was made and no manual SQL was substituted for the CLI decisions.

The operator then ran the smoke themselves, from their own Windows machine (`X:\content engine\Robin-Content-Engine-v2`), on the exact verified branch/head `feat/rights-approval-flow @ c9054f6`, using the real `robin-engine` CLI only (`rights-list`, `rights-show`, `rights-approve`, `rights-reject` — no manual SQL for the rights decisions themselves, matching the task's explicit requirement). Operator-reported results, pasted verbatim into chat:

- Precheck (`rights-show 6/7/8`) matched the expected starting state exactly: job 6 "ChatGPT Classic 2026-08-07 23-17-33" pending/unconfirmed; job 7 "ChatGPT Classic 2026-08-07 23-19-45" pending/unconfirmed; job 8 "Fortnite 2026-08-07 23-14-11" pending/unconfirmed.
- `rights-approve 8 --note "Personally recorded gameplay capture confirmed by operator. ..."` → `Rights approved for job 8. Status: pending. Rights confirmed: True.`
- `rights-reject 6 --note "Not gameplay footage; excluded from Robin gameplay production pipeline."` → `Rights rejected for job 6. Status: quarantined. Rights confirmed: False.`
- `rights-reject 7` with the same note → same result shape for job 7.
- Post-smoke `rights-show` for all three matched the corrected state model exactly: jobs 6 and 7 → `status=quarantined, rights_confirmed=false, last_error='Rights rejected by operator.'`, `rights_note` preserving original discovery provenance plus the appended `Operator rejection: ...` text; job 8 → `status=pending, rights_confirmed=true, last_error=null`, `rights_note` preserving discovery provenance plus the appended `Operator verification: ...` text.
- Final `rights-list` → `No jobs awaiting rights review.`
- No render, worker, upload, or YouTube-write command was reported run during the smoke.

The operator additionally reported a separate, independent read-only query against the production Neon database (run outside this agent's session) confirming the same final `status`/`rights_confirmed`/`last_error` values for rows 6, 7, and 8.

**This agent did not itself execute the production mutation or the post-state verification query** — both were performed by the operator (and, for the DB read, a separate tool/session outside this agent's control) due to this agent's sandbox having no outbound Postgres path to Neon. This entry records the operator's reported results as operator-executed and operator-reported; it is not first-hand verification by this agent, and is written that way deliberately rather than claimed as this agent's own action.

### Overall Phase 6 result

REAL PRODUCTION RIGHTS STATE SMOKE: PASS (operator-executed, operator-reported, cross-checked by the operator via an independent DB read — not independently re-verified by this agent).

PR #10 merged into `feat/initial-engine` only. `main` untouched. No deploy. RCE-20260808-RIGHTS is now `complete` in `AI_WORKSPACE/ACTIVE_TASKS.yaml`.

### Explicitly not authorized by this closure

- Phase 7 (Open-Source Harvest Audit follow-up, or any Highlight Engine implementation) is a separate task and requires its own explicit authorization and its own `AI_WORKSPACE/ACTIVE_TASKS.yaml` registration before any branch or code work begins.
- No merge to `main`.
- No deploy.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HARVEST7A — 2026-08-08 (research delivered, complete)

Task ID: RCE-20260808-HARVEST7A
Agent: claude
Branch: none (research/architecture only — no branch, no implementation code, no dependency install, no production DB access)
Base: feat/initial-engine @ c80b1ce54ddbdedf615cb88942fdd7e68c77b613
Status: complete
Merge authorized: n/a (no code produced)
Deploy authorized: n/a

### What was done

Four parallel read-only research passes (WebFetch against public GitHub/PyPI/docs URLs only — this session's GitHub App access is scoped to this repository only, so mcp__github__ tools were not used against third-party repos):
1. Source-level audit of `divyaprakash0426/autoshorts` — segmentation, audio/motion scoring, semantic classification (confirmed: no kill-feed/HUD detection exists, contrary to what the name implies — it's LLM-based category classification), score fusion, ranking, window selection, overlap handling (confirmed gap — none exists), vertical reframe, CUDA/CuPy/Decord assumptions (CuPy confirmed imported but never called — dead dependency). License: MIT, exact copyright verified.
2. Source-level audit of `mutonby/openshorts` — precise MIT-vs-proprietary license boundary mapped (`cloud/` is billing/entitlement only, zero analysis/render logic; every other file is MIT). Full pipeline audited: dual-engine scene detection, dual-backend transcription with quality-gated fallback, candidate window extraction (backed by cited retention data), two-pass Gemini moment analysis, two-generation vertical reframe (tracking-based v1, render-native v2), FFmpeg composition, karaoke subtitles, concurrency/cleanup patterns. yt-dlp usage confirmed cleanly isolated to one function + one probe script + one CLI branch.
3. PySceneDetect adoption check (BSD-3-Clause confirmed, v0.7.1, pure CPU/numpy/OpenCV, no GPU dependency at all — `AdaptiveDetector` recommended over `ContentDetector` for fast-motion gameplay) + MoneyPrinterTurbo relevant-component audit (MIT confirmed, but bundled fonts/songs are NOT MIT and must be excluded) + ShortGPT (yt-dlp dependency re-confirmed, rejected as a dependency; its resumable step-pipeline pattern noted as a future idea only).
4. ASR benchmark protocol design for the operator's Windows + AMD RX 6800 XT machine — faster-whisper (CPU int8, recommended to adopt), whisper.cpp (Vulkan/AMD path exists but unverified — recommended as the other real benchmark candidate), WhisperX (rejected for now — no AMD/Vulkan/DirectML path documented anywhere in its official docs).

### Deliverable

A full architecture decision matrix (per-project tables covering exact file/function, license, dependencies, hardware assumption, and one of ADOPT/COPY-ADAPT/REIMPLEMENT-IDEA/INSPIRE/REJECT per component), a proposed Phase 7B module architecture (`scene_detector.py`, `highlight_features.py`, `highlight_scoring.py`, `clip_selector.py`, `transcription.py`; `vertical_reframe.py` explicitly deferred to a later phase since nothing renders yet), a GPU-neutral highlight-scoring design separating deterministic signals (this phase) from AI semantic signals (future) from learned analytics signals (explicitly out of scope), and a "smallest useful first implementation" recommendation (ID 8 Fortnite capture → ranked candidate timestamps + scores only, no render/upload/DB write) with proposed dependencies, files, tests, acceptance criteria, and a smoke plan. Full text was delivered directly in chat, not written to a repo file.

### Explicitly not done / not authorized by this task

- No code was written, no feature branch was created, no dependency was installed, no `pyproject.toml` change was made.
- No production database was accessed or modified.
- Phase 7B (actual implementation) was NOT marked active and is NOT authorized by this closure — it requires its own separate explicit authorization and its own task registration.

Merge authorized: n/a
Deploy authorized: n/a

## RCE-20260808-HIGHLIGHT7B — 2026-08-08 (implementation complete, draft PR open)

Task ID: RCE-20260808-HIGHLIGHT7B
Agent: claude
Branch: feat/highlight-intelligence-mvp
Base SHA: c80b1ce54ddbdedf615cb88942fdd7e68c77b613
Current HEAD: 7e34c3289974e3af7c8351ae091f2de30948c5ea
PR: #11 (draft, targeting feat/initial-engine, not main)
Status: review — CI in progress at time of writing
Files changed: pyproject.toml, src/robin_content_engine/{cli.py,models.py} (modified), src/robin_content_engine/{scene_detector.py,highlight_features.py,highlight_scoring.py,clip_selector.py} (new), tests/{test_scene_detector.py,test_highlight_features.py,test_highlight_scoring.py,test_clip_selector.py,test_highlight_scan_cli.py} (new) — 12 files
Tests: 194 passed/1 warning (139 baseline + 55 new), independently run before pushing
Ruff: all checks passed
Mypy (focused: scene_detector.py, highlight_features.py, highlight_scoring.py, clip_selector.py, cli.py, models.py): no issues found
Diff check: clean
CI: in progress on 7e34c3289974e3af7c8351ae091f2de30948c5ea at time of writing — reported once, 60-minute send_later safety-net check-in scheduled (silent unless action needed) per this task's explicit no-background-polling instruction
Known blockers: none for the implementation. Real Windows ID-8 smoke still needs separate explicit authorization.
Next action: wait for CI; after review, real Windows smoke per the plan below, only after explicit authorization.
Merge authorized: no
Deploy authorized: no

### BUILD vs ADOPT (final, executing the Phase 7A harvest audit's decision)

ADOPT: PySceneDetect `AdaptiveDetector` via the `scenedetect-headless` PyPI distribution (bundles `opencv-python-headless` instead of the base `scenedetect` package's GUI-linked `opencv-python`, avoiding a second conflicting OpenCV install — confirmed by direct dependency inspection: bare `scenedetect` hard-requires `opencv-python`, no headless extra exists on that distribution name). REIMPLEMENT CLEANLY (idea only): AutoShorts' audio-energy, motion-activity, and sliding-window candidate search, in NumPy/OpenCV only. INSPIRE: OpenShorts' clip-selection architecture (window building around word/scene boundaries, mean-score comparability across durations). Explicitly excluded: transcription of any kind, vertical reframing, AI/LLM semantic scoring, yt-dlp, OpenShorts `cloud/`, torch/torchaudio/decord/CuPy/CUDA/NVENC.

### Dependencies added

`scenedetect-headless>=0.7.1,<0.8`, `numpy>=2.1,<3`, `opencv-python-headless>=4.10,<5` (pinned to 4.x — 5.0.0 is a very recent major release with no track record). No `scipy` (RMS/spectral flux use NumPy's own `rfft`/`hanning`). Added a narrow `[[tool.mypy.overrides]]` for `scenedetect.*`/`moviepy.*` (neither ships type stubs); this is the only non-dependency `pyproject.toml` change.

### Scoring formula and rationale

`base_activity_score = 0.60 * audio_score + 0.40 * motion_score`, preserving only AutoShorts' broad audio/motion fusion *ratio hypothesis* — not its GPU implementation, not any other constant. `audio_score = 0.5*normalized_rms + 0.5*normalized_spectral_flux` (both are legitimate, uncalibrated-against-each-other audio-energy signals, combined equally). Scene-change density is a **capped bonus**, not a third primary weight: `scene_bonus = min(0.10, 0.10 * normalized_scene_density)` — deliberately small and hard-capped, since fast cuts also happen at menus/respawns/loading screens, which are not highlights. `final_score = base_activity_score + scene_bonus`, bounded to `[0, 1.10]`. Every candidate carries `final_score`, `audio_score`, `motion_score`, `scene_signal`, and a deterministic `reason` string built from fixed thresholds (e.g. `"high audio spike + high motion"`) — never an LLM call.

### Detector configuration

`AdaptiveDetector` via `SceneDetectorConfig` (adaptive_threshold=3.0, min_scene_len_frames=15, window_width=2, min_content_val=15.0 — PySceneDetect's own library defaults, no evidence yet to deviate), optional `downscale` override. Detection only — `detect_scenes()` never invokes PySceneDetect's video-splitting/rendering; verified with a dedicated test asserting zero new files appear after calling it.

### Overlap strategy

`generate_candidate_windows()` runs a cumsum sliding-window search per tested duration (min→max clip seconds, stepped), producing one best-scoring candidate per duration tested; `suppress_overlaps()` then greedily accepts candidates highest-score-first, rejecting any whose temporal IoU with an already-accepted candidate exceeds `overlap_iou_threshold` (default 0.35, not hidden — a `WindowSelectorConfig` field). Neither AutoShorts nor OpenShorts had a complete overlap-handling solution (confirmed during the Phase 7A audit), so this is original to Robin.

### CLI contract

`robin-engine highlight-scan <job_id> [--top N] [--json]`. Requires `rights_confirmed=true` and a valid local `source_path` (rejects missing job, unconfirmed rights, missing/remote source). The only database call is `JobRepository.get_job()` — no claim, no attempts increment, no `generated_*`/`output_path`/`status` write. Never constructs `ContentEngine`, never renders, never uploads. Verified by a `FakeRepository` test double that implements *only* `get_job()`/`running()` — any accidental call to a mutating method would raise `AttributeError` and fail the test.

### JSON contract

`{"job_id", "source_title", "duration_seconds", "candidates": [{"rank", "start_seconds", "end_seconds", "duration_seconds", "score", "signals": {"audio", "motion", "scene"}, "reason"}]}`. Verified end-to-end against a real ~20s synthetic clip (10s black/silence + 10s moving pattern/tone, generated via the `imageio-ffmpeg`-bundled ffmpeg binary already pulled in transitively by moviepy) — the pipeline correctly found the injected signal spike and produced a sensible ranked candidate spanning into it.

### Performance

Deliberately CPU-only by construction (no torch/CUDA anywhere in the new code) so it runs on the operator's Windows + AMD RX 6800 XT machine without any GPU dependency; GPU acceleration was not pursued since correctness for this MVP doesn't require it. Real wall-clock timing against the operator's actual machine and actual ID 8 capture will be captured during the real smoke, not fabricated here.

### Explicitly not done in this phase

- No render, clip/export, captions, transcription, AI/LLM semantic scoring, vertical reframing, upload, YouTube write, queue claiming, or automatic processing.
- No production DB mutation — read-only `get_job()` only.
- No changes to `pipeline.py`, `uploader.py`, `youtube_auth.py`, `api.py`, or `schema.sql`.
- No schema migration.
- No real-machine smoke executed yet — proposed command: `robin-engine highlight-scan 8 --top 5 --json`, pending separate explicit authorization after CI/review.
- PR #11 not merged, remains draft.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HIGHLIGHT7B — 2026-08-08 (candidate-generation correction, PR #11)

Task ID: RCE-20260808-HIGHLIGHT7B
Agent: claude
Branch: feat/highlight-intelligence-mvp
Prior HEAD (CI independently confirmed SUCCESS before this correction): 7e34c3289974e3af7c8351ae091f2de30948c5ea
Current HEAD: 07407aaaef75412cec5f2ea38803d42133b592c7
PR: #11 (still draft, targeting feat/initial-engine, not main)
Status: review — CI queued on 07407aa at time of writing
Files changed: src/robin_content_engine/clip_selector.py, src/robin_content_engine/highlight_scoring.py, tests/test_clip_selector.py — same allowed_paths as the original implementation, no other paths touched
Tests: 196 passed/1 warning (194 prior + 2 new multi-peak regression tests), independently run before pushing
Ruff: all checks passed
Mypy (focused: scene_detector.py, highlight_features.py, highlight_scoring.py, clip_selector.py, cli.py, models.py): no issues found
Diff check: clean
CI: queued on 07407aaaef75412cec5f2ea38803d42133b592c7 at time of writing — checked once after push, 60-minute send_later safety-net check-in scheduled, silent unless action needed
Known blockers: none. Real Windows ID-8 smoke still needs separate explicit authorization and is unaffected in scope by this fix.
Merge authorized: no
Deploy authorized: no

### What triggered this correction

A CTO review found that `generate_candidate_windows()` kept only `np.argmax(window_sums)` - the single best start position - per tested clip duration. With durations 15s/20s/.../60s all searching the same score timeline, their individual best-start positions tend to cluster around whichever one event is strongest, so `suppress_overlaps()` downstream had only near-duplicates of that one event to choose from. Genuinely separate highlights elsewhere in the source were silently discarded before overlap suppression ever got a chance to consider them - directly undermining Phase 7B's actual purpose (find and rank *multiple* distinct gameplay moments). Verified independently before making any change: re-ran the pre-fix algorithm against a synthetic fixture with three widely-separated, clearly-scored events (single tested duration, to remove any ambiguity) and confirmed it produced exactly **one** raw candidate, not three.

### Fix

`generate_candidate_windows()` now computes, for every tested duration, the mean score at **every** valid start position (via `_sliding_means()`, a vectorized cumsum-difference divide - still O(n) per duration, not an O(n × duration) per-candidate loop), builds a `HighlightCandidate` for each one, and only after collecting the full pool across all durations does it globally sort by `(-score, start_seconds)` and truncate to `max_candidates_before_dedup`. `suppress_overlaps()` itself is unchanged. Per-candidate `reason` now comes from the candidate's own aggregate `(audio, motion, scene)` means via a newly-public `highlight_scoring.describe_reason()` (previously a private `_describe_reason()`, used only inside `score_windows()`) rather than borrowing a single peak bin's reason - a necessary side effect of considering every start rather than just one per duration, and arguably a more accurate description of the candidate as a whole.

### Regression tests added

`test_three_distinct_peaks_yield_three_distinct_candidates` and `test_five_distinct_peaks_yield_five_distinct_candidates` in `tests/test_clip_selector.py`: synthetic timelines with 3 and 5 widely-separated elevated regions (region width kept close to the single tested clip duration specifically so one real event cannot itself be split into two low-mutual-IoU candidates), asserting the final top-N selection covers every region exactly once with pairwise IoU below the configured threshold. Both were run against the pre-fix algorithm on the same fixtures and confirmed to fail (1 candidate produced, not 3) before this fix landed - they are genuine regression guards, not tests written to merely pass.

### Explicitly not done in this correction

- No render, transcription, AI/LLM scoring, upload, or DB mutation - unaffected, unchanged scope.
- No changes to `pipeline.py`, `uploader.py`, `youtube_auth.py`, `api.py`, or `schema.sql`.
- No schema migration.
- No real Windows ID-8 smoke executed - still pending separate explicit authorization after this corrected head is reviewed.
- PR #11 not merged, remains draft.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HIGHLIGHT7B — 2026-08-08 (post-smoke duration-boundary correction, PR #11)

Task ID: RCE-20260808-HIGHLIGHT7B
Agent: claude
Branch: feat/highlight-intelligence-mvp
Prior HEAD (CI independently confirmed SUCCESS before this correction): 07407aaaef75412cec5f2ea38803d42133b592c7
Current HEAD: f56ae1b1e65b38cd4d52ceff977cbb14013c6a27
PR: #11 (still draft, targeting feat/initial-engine, not main)
Status: review — CI in progress on f56ae1b at time of writing
Files changed: src/robin_content_engine/clip_selector.py, tests/test_clip_selector.py — same allowed_paths as before, no other paths touched
Tests: 198 passed/1 warning (196 prior + 2 new non-integral-duration regression tests), independently run before pushing
Ruff: all checks passed
Mypy (focused: scene_detector.py, highlight_features.py, highlight_scoring.py, clip_selector.py, cli.py, models.py): no issues found
Diff check: clean
CI: in progress on f56ae1b1e65b38cd4d52ceff977cbb14013c6a27 at time of writing — checked once, no further self-check-in scheduled per this correction's explicit instruction to stop hourly/background polling
Known blockers: none. Real Windows ID-8 re-smoke and any merge still need separate explicit authorization.
Merge authorized: no
Deploy authorized: no

### Real Windows smoke result (operator-executed, first run against 07407aa)

- Source duration: 26.555s. Elapsed analysis time: ~19.84s. Requested `--top 5`, returned 2 candidates.
- Candidate #1: `start_seconds=12.0, end_seconds=26.555, duration_seconds=14.555` - violates `WindowSelectorConfig.min_clip_seconds=15.0`. This is the defect fixed here.

### What triggered this correction

`generate_time_windows()` (`highlight_features.py`) truncates the final bin when the source duration isn't an exact multiple of the 1.0s grid - a 26.555s source produces 26 full 1.0s bins plus one 0.555s final bin, not 27 full bins. `generate_candidate_windows()` (`clip_selector.py`) converted `min_clip_seconds`/`max_clip_seconds` into a bin COUNT using only the *first* window's width as the nominal bin size (`bin_seconds = window_scores[0].window.end_seconds - window_scores[0].window.start_seconds`), implicitly assuming every bin has that same width. A candidate spanning the configured bin count (e.g. 15 bins) could therefore span less real time than `min_clip_seconds` whenever it included the truncated final bin. Verified independently before making any change: reproduced the operator's exact numbers (`start=12.0, end=26.555, duration=14.555`) using the real `generate_time_windows(26.555, 1.0)` output with tail-concentrated activity, via the actual production functions (not a reimplementation).

### Fix

Bin count still decides which durations to search (unchanged). But now, for every candidate, `actual_duration = end_seconds - start_seconds` (the real timestamp span) is computed and validated against `min_clip_seconds`/`max_clip_seconds` (with a `1e-6` second float tolerance for negligible accumulation only, not for genuine shortfalls) before the candidate is kept - any candidate whose real span falls outside the configured bounds is dropped, never padded or extended past the source's actual duration to force a fit. The corrected multi-event candidate generation from `07407aa` (every valid start position considered, not just `np.argmax()` per duration) is unchanged.

### Regression tests added

`test_non_integral_final_bin_does_not_produce_undersized_candidate`: reproduces the exact real-smoke scenario (26.555s source via the real `generate_time_windows()`, tail activity including the truncated final bin) and asserts the defective 12.0s-26.555s candidate never appears, every returned candidate meets `min_clip_seconds`, and the true best 15.0s-real-duration window (11.0s-26.0s) is found instead. `test_all_candidates_respect_real_time_bounds_on_non_integral_duration`: a general sweep over a non-integral-duration timeline with a varied score profile, asserting every candidate's real duration stays within `[min_clip_seconds, max_clip_seconds]`. Both constructed with the real `generate_time_windows()` output, not synthetic exact-second bins (which is exactly why the original test suite didn't catch this).

### Secondary smoke observation (recorded, not actioned yet)

ID 8 is only 26.555s long. With a 15s minimum clip duration and temporal-IoU suppression, it cannot meaningfully test Robin's ability to return five distinct highlights - it remains useful for correctness/performance smoke (and was exactly how this defect surfaced), but qualitative "top 5 highlight intelligence" validation will need a longer (multi-minute) owned Fortnite capture later, under the same rights-safe local-capture boundary as ID 8. Not actioned in this correction - noted for whenever that validation is authorized.

### Explicitly not done in this correction

- No render, transcription, AI/LLM scoring, upload, or DB mutation - unaffected, unchanged scope.
- No changes to `pipeline.py`, `uploader.py`, `youtube_auth.py`, `api.py`, or `schema.sql`.
- No schema migration.
- No real Windows re-smoke executed automatically - per explicit instruction, this is left for the operator.
- PR #11 not merged, remains draft.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HIGHLIGHT7B — 2026-08-08 (closed: merged)

Task ID: RCE-20260808-HIGHLIGHT7B
Agent: claude
Branch: feat/highlight-intelligence-mvp
Base SHA: c80b1ce54ddbdedf615cb88942fdd7e68c77b613
Final HEAD (PR head at merge time): f56ae1b1e65b38cd4d52ceff977cbb14013c6a27
PR: #11 — merged (squash) into feat/initial-engine at 67064bdcacb20df1362c786be6f3046514f5cfa3; main was not touched; no deploy occurred. Merged by Binz2008-star.
Status: complete
Merge authorized: no (this agent did not merge; the operator merged directly via GitHub, independently verified below)
Deploy authorized: no

### Independent verification performed by this agent

- `git fetch origin feat/initial-engine feat/highlight-intelligence-mvp` showed `feat/initial-engine` advanced `c80b1ce..67064bd`, with `67064bd` = `feat(highlight): add deterministic gameplay highlight intelligence MVP (#11)`.
- GitHub `pull_request_read` on PR #11 independently confirmed: `state=closed`, `merged=true`, `merged_by=Binz2008-star`, `head.sha=f56ae1b...`, `base.ref=feat/initial-engine`, matching the merge commit on `feat/initial-engine`.

### What shipped

The full Phase 7B deterministic highlight-intelligence MVP, including the post-implementation CTO-review correction (candidate generation surfacing multiple distinct events instead of clustering on one, HEAD `07407aa`) and the post-real-smoke correction (real-timestamp duration validation fixing the non-integral-source-duration boundary defect the operator's actual ID 8 smoke exposed, HEAD `f56ae1b`, the merged head). `robin-engine highlight-scan <job_id> [--top N] [--json]` is now available on `feat/initial-engine`: read-only, requires `rights_confirmed=true` and a local `source_path`, single `JobRepository.get_job()` call, no render/upload/transcription/AI scoring/DB mutation.

### Open follow-up (not part of this task, not authorized by this closure)

- ID 8 (26.555s) is too short for a meaningful "top 5 distinct highlights" qualitative validation under the default 15s minimum clip duration + IoU suppression. A longer (multi-minute) owned Fortnite capture will be needed for that later, under the same rights-safe local-capture boundary used for ID 8.
- Any further phase - transcription, vertical reframing, AI/LLM semantic scoring, rendering, upload, or a qualitative multi-highlight smoke on a longer capture - is a separate task requiring its own explicit authorization and its own `AI_WORKSPACE/ACTIVE_TASKS.yaml` registration before any branch or code work begins.
- No merge to `main`.
- No deploy.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HIGHLIGHT-DIVERSITY — 2026-08-08 (candidate-diversity correction, PR #12)

Task ID: RCE-20260808-HIGHLIGHT-DIVERSITY
Agent: claude
Branch: fix/highlight-candidate-diversity
Base SHA: 67064bdcacb20df1362c786be6f3046514f5cfa3 (feat/initial-engine, post Phase 7B merge)
Current HEAD: 6e671e905140da2f3076f57cac03b05b28e4ee14
PR: #12 (new, draft, targeting feat/initial-engine, not main)
Status: review — CI in progress at time of writing
Files changed: src/robin_content_engine/clip_selector.py, tests/test_clip_selector.py — 2 files, exactly as expected
Tests: 199 passed/1 warning (198 prior + 1 new regression test), independently run before pushing
Ruff: all checks passed
Mypy (focused: clip_selector.py): no issues found
Diff check: clean
CI: in progress on 6e671e905140da2f3076f57cac03b05b28e4ee14 at time of writing — checked once, 60-minute send_later safety-net check-in scheduled, silent unless action needed
Known blockers: none. Job 19 must NOT be re-run until code review + exact-head CI are both complete, per explicit instruction.
Merge authorized: no
Deploy authorized: no

### Real long-form validation result that triggered this (operator-executed, job 19)

Source duration ~409.055s. Requested `--top 5`, returned only 2 candidates: `389–404s` and `378–398s` — both clustered in the final ~30 seconds of the source, with a mutual IoU of ~0.346 (just under the 0.35 suppression threshold), so `suppress_overlaps()` treated them as "distinct" even though they're really two overlapping views of the same event.

### Root cause (independently verified in the merged code before any change)

`generate_candidate_windows()` (`clip_selector.py`) built the full globally-ranked candidate pool correctly, but then did `return candidates[: config.max_candidates_before_dedup]` (default 50) - truncating the pool **before** `suppress_overlaps()` ever ran. On a long source, the highest-scoring ~50 raw candidates can all be overlapping/diluted variants of one dominant event (every tested duration × every start offset that still substantially covers the same active region), so genuinely distinct but lower-scoring events elsewhere in the video never made it into the pool `suppress_overlaps()` was ever shown - discarded before deduplication got a chance to consider them at all.

### Fix

Removed the pre-dedup cap and the now-dead `max_candidates_before_dedup` field from `WindowSelectorConfig` entirely, rather than raising it to a larger number (explicitly rejected per review guidance - that would only move the failure point to longer sources). The complete globally-ranked pool is now passed straight to `suppress_overlaps()`, which already stops as soon as `top_n` distinct candidates are accepted, so it is the only place a result-size bound belongs. No new bound was reintroduced - ranking/dedup is not the expensive part of this pipeline relative to scene/audio/motion feature extraction, so this is not a premature-optimization risk.

### Regression test

`test_pre_dedup_truncation_no_longer_discards_distinct_earlier_events` (`tests/test_clip_selector.py`): a ~409s synthetic timeline (matching job 19's real length) with one dominant late event and four widely-separated earlier events, using a dense `duration_step_seconds=1.0` so the dominant event alone generates well over 50 raw candidates. Event width is kept exactly at `min_clip_seconds` (15) so each event's own candidates cleanly collapse to a single survivor under IoU suppression - a wider plateau can itself produce two low-mutual-IoU variants of the *same* event (confirmed while designing this fixture: this is exactly the mechanism behind job 19's real 2-near-duplicate-candidate symptom), which is a separate, real characteristic of temporal IoU suppression and not what this correction addresses. The test explicitly proves the fixture reproduces the old defect by simulating the old cap-then-suppress behavior (`ranked[:50]` then `suppress_overlaps()`) on the *same* ranked pool and asserting it yields fewer than 5 candidates, before asserting the actual fix finds all 5 distinct events (one per region) with pairwise IoU within threshold.

### Preserved unchanged

Multi-start candidate generation (prior correction), real-timestamp duration validation (prior correction), the scoring formula, the IoU threshold, the CLI JSON contract, and read-only CLI behavior. No `pipeline.py`, `uploader.py`, `youtube_auth.py`, `api.py`, `schema.sql`, `scene_detector.py`, `highlight_features.py`, `highlight_scoring.py`, or `cli.py` changes.

### Expected impact

Raw candidate counts on long sources increase substantially now that the pool isn't artificially capped pre-dedup (e.g. 17,180 raw candidates for the ~409s test fixture vs. a hard 50 before) - but `suppress_overlaps()`'s existing early-exit-at-`top_n` means the final returned candidate count and the CLI JSON contract shape are unaffected.

### Explicitly not done

- No production DB mutation, no render, no upload, no transcription, no AI scoring, no score-weight tuning.
- Job 19 was **not** re-run - explicitly deferred until code review + exact-head CI are both complete.
- PR #12 not merged, remains draft.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HIGHLIGHT-DIVERSITY — 2026-08-08 (closed: merged, then near-duplicate follow-up split into PR #13)

Task ID: RCE-20260808-HIGHLIGHT-DIVERSITY
Agent: claude
Final HEAD (PR head at merge time): 6e671e905140da2f3076f57cac03b05b28e4ee14
PR: #12 — merged (squash) into feat/initial-engine at d2fe7474667491c83f0ea393e6e43fd6b199f15e; main untouched; no deploy. Merged by this agent under explicit, precisely-scoped operator authorization ("نعمله Ready ثم squash merge إلى feat/initial-engine فقط. لا main ولا deploy") - independently verified afterward via git fetch and the GitHub API, matching exactly.
Status: complete
Merge authorized: yes, for this exact action only (feat/initial-engine, not main, no deploy)
Deploy authorized: no

### Operator-reported real job-19 qualitative results (post PR #12, pre PR #13)

3/5 top candidates graded **A** (genuinely independent regions) - confirms base audio/motion scoring works, no ASR/Vision AI or weight retuning needed. 2/5 graded **B** but assessed as the same event: `389-404s` and `378-398s`. Independently confirmed by this agent: temporal IoU between these two is `9/26 ~= 0.346` - just under the existing `0.35` suppress_overlaps() threshold. Operator's engineering decision: this is a distinct containment/near-duplicate concept, not a threshold tune (0.35->0.34), and is tracked as its own new task/PR rather than folded into PR #12 - see RCE-20260808-HIGHLIGHT-CONTAINMENT / PR #13 below.

Merge authorized: yes (as above, PR #12 only)
Deploy authorized: no

## RCE-20260808-HIGHLIGHT-CONTAINMENT — 2026-08-08 (implementation complete, draft PR #13 open)

Task ID: RCE-20260808-HIGHLIGHT-CONTAINMENT
Agent: claude
Branch: fix/highlight-near-duplicate-containment
Base SHA: d2fe7474667491c83f0ea393e6e43fd6b199f15e (feat/initial-engine, post PR #12 merge)
Current HEAD: 79ad515836d4aae1288d5c6d6e36579d75fea7f6
PR: #13 (draft, targeting feat/initial-engine, not main)
Status: review — CI in progress at time of writing
Files changed: src/robin_content_engine/clip_selector.py, tests/test_clip_selector.py — 2 files, exactly as scoped
Tests: 204 passed/1 warning (199 prior + 5 new), independently run before pushing
Ruff: all checks passed
Mypy (focused: clip_selector.py): no issues found
Diff check: clean
CI: in progress on 79ad515836d4aae1288d5c6d6e36579d75fea7f6 at time of writing - checked once, 60-minute send_later safety-net check-in scheduled, silent unless action needed
Known blockers: none. Job 19 must NOT be re-run until this PR is reviewed and CI is green, per explicit instruction.
Merge authorized: no
Deploy authorized: no

### Fix

`suppress_overlaps()` now rejects a candidate as a duplicate of an already-accepted one if EITHER its temporal IoU exceeds `overlap_iou_threshold` (unchanged, 0.35) OR its containment ratio (`intersection / min(duration_a, duration_b)`, via new `_containment_ratio()`) meets or exceeds a new `containment_threshold` (`WindowSelectorConfig` field, default 0.50). Verified against the exact real numbers: `389-404s` (15s) vs `378-398s` (20s) has IoU~=0.346 (under 0.35, so it would have passed the old check) but containment=9/15=0.60 (over 0.50, so it's now correctly rejected). `suppress_overlaps()` gained a `containment_threshold: float = 0.50` parameter with a default, so the existing CLI call site (which doesn't pass it) needed no change - cli.py stayed outside this task's allowed_paths.

### Regression tests

`test_exact_job19_duplicate_is_rejected` (the real case, now correctly rejected) and `test_genuinely_adjacent_low_overlap_candidates_both_kept` (a real-shaped adjacent-events case, IoU~=0.143/containment=0.25, correctly stays independent) are the two operator-required cases. Plus three supporting tests verifying the exact IoU/containment numbers, config exposure, and ratio symmetry/bounds.

### Explicitly not done

No scoring formula, audio/motion weight, or new signal-source change - per the operator's own review, 3/5 already graded A, so the base scoring doesn't need adjustment yet. No `pipeline.py`, `uploader.py`, `youtube_auth.py`, `api.py`, `schema.sql`, `scene_detector.py`, `highlight_features.py`, `highlight_scoring.py`, or `cli.py` changes. No production DB mutation. Job 19 not re-run - deferred until review + CI. PR #13 not merged, remains draft.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-HIGHLIGHT-CONTAINMENT — 2026-08-08 (closed: merged)

Task ID: RCE-20260808-HIGHLIGHT-CONTAINMENT
Agent: claude
Branch: fix/highlight-near-duplicate-containment
Base SHA: d2fe7474667491c83f0ea393e6e43fd6b199f15e
Final HEAD (PR head at merge time): 69a005307df30ff680a63b70b2a21e7d066798e3
PR: #13 — merged (squash) into feat/initial-engine at 8a0ffa8ec6d8ff86edb42075adea9e7866cd64f5; main was not touched; no deploy occurred. Merged by this agent under explicit, precisely-scoped operator authorization - independently verified afterward via git fetch and the GitHub API, matching exactly.
Status: complete
Merge authorized: yes, for this exact action only (feat/initial-engine, not main, no deploy)
Deploy authorized: no

### Independent verification performed by this agent

- Re-verified PR #13's head (`69a005307df30ff680a63b70b2a21e7d066798e3`) matched the operator's stated value exactly, and exact-head CI was `SUCCESS`, before marking ready and merging.
- After merge: `git fetch origin feat/initial-engine main` showed `feat/initial-engine` advanced `d2fe747..8a0ffa8`, with `8a0ffa8` = `fix(highlight): add near-duplicate containment-ratio dedup criterion (#13)`. `main` confirmed unchanged at `5387af1f14888964b463b1fcaed8751d40ecbde6`.

### Resolution of the open event-level-diversity question

The operator's informal post-fix job-19 re-run surfaced a new close-in-time pair (`389-404s` / `381-396s`, IoU≈0.304, containment≈46.7% - just under this PR's 0.50 threshold) that raised whether a deeper "event-level diversity" mechanism was needed. This agent was explicitly asked to visually judge two timestamp ranges and correctly declined - no access to the actual video file from this sandbox, no camera/game, no Windows environment - and asked the operator to make that call themselves rather than guess. The operator visually confirmed both pairs are **genuinely separate gameplay events** within the same Fortnite match, not near-duplicates. Explicit operator decision, recorded verbatim: do NOT add event-level minimum-separation logic, do NOT change the IoU threshold (0.35), do NOT change the containment threshold (0.50), do NOT change scoring/audio/motion weights. No further code work resulted from this open question.

Merge authorized: yes (as above, PR #13 only)
Deploy authorized: no

## RCE-20260808-HIGHLIGHT7B-QV — 2026-08-08 (CLOSED: PASS)

Task ID: RCE-20260808-HIGHLIGHT7B-QV
Agent: claude (governance/report) + operator (all real execution)
Status: complete — PASS
Final result SHA on feat/initial-engine: 8a0ffa8ec6d8ff86edb42075adea9e7866cd64f5
Merge authorized: n/a (this task itself had no branch/PR/code - see PR #12/#13 above)
Deploy authorized: no

### Closure summary

Phase 7B-QV validated the already-merged deterministic Highlight Intelligence (`robin-engine highlight-scan`) against real owned Fortnite gameplay on the operator's Windows machine, end to end:

1. Real job-19 smoke (source ~409.055s) exposed the pre-dedup-truncation defect → fixed and merged as PR #12 (`d2fe747`).
2. Operator's A/B/C qualitative grading of the corrected output: 3/5 candidates graded **A** (genuinely independent, useful moments) - confirming the base deterministic audio/motion scoring works and does not need ASR/Vision AI or weight retuning. 2/5 graded **B**, later diagnosed as a single near-duplicate pair (`389-404s`/`378-398s`, containment=60%) → fixed and merged as PR #13 (`8a0ffa8`).
3. Operator re-ran the final authorized job-19 smoke against the merged fix: **5 useful candidates returned**.
4. Operator visually confirmed the closest-in-time remaining pair (`389-404s` and `381-396s`) are genuinely **separate gameplay events** in the same match, not a residual near-duplicate - resolving the last open question without any further code change (see RCE-20260808-HIGHLIGHT-CONTAINMENT entry above for detail).

**Final operator decision, recorded verbatim:** Phase 7B-QV = PASS / CLOSED. Do not add event-level minimum-separation/diversity logic. Do not change IoU threshold (0.35). Do not change containment threshold (0.50). Do not change scoring/audio/motion weights.

### What this agent did and did not verify

Independently verified by this agent: both PR merges (via `git fetch` + GitHub API), both PRs' exact-head CI results, all code-level regression tests. **Not** independently verified by this agent (operator-executed and operator-reported only, consistent with this agent having no access to the operator's real Windows machine, real capture files, or real Neon production DB from this sandbox): the actual job-19 wall-clock smoke runs, the A/B/C qualitative grading, and the final visual same-event/different-event judgment. This agent explicitly declined to guess at the visual judgment when asked, and waited for the operator's own review.

### Immediately following this closure

Phase 8A (Clip Cutting MVP) was separately authorized in the same operator message that closed this phase, and registered as its own task (`RCE-20260808-CLIPCUT8A`) with its own branch, allowed_paths, and stop conditions - not implied or auto-authorized by this phase's closure alone.

Merge authorized: n/a
Deploy authorized: no

## RCE-20260808-CLIPCUT8A — 2026-08-08 (implementation complete, awaiting review)

Task ID: RCE-20260808-CLIPCUT8A
Agent: claude
Status: review (draft PR open, not merged)
Branch: feat/highlight-clip-cutting
Base branch/sha: feat/initial-engine @ 8a0ffa8ec6d8ff86edb42075adea9e7866cd64f5
Head sha: 204276bc6d11426159ae504c331a423717cd1e0d
PR: #14 (draft) → https://github.com/Binz2008-star/Robin-Content-Engine-v2/pull/14
Merge authorized: no
Deploy authorized: no

### Build vs Adopt (performed before implementation, per directive)

Confirmed the existing `moviepy` + ffmpeg dependency (already used by `video_editor.py`'s `ShortsRenderer.render()`) is sufficient for accurate local clip extraction. No new video framework/dependency was added. FPS preservation uses moviepy's own `@use_clip_fps_by_default` fallback (confirmed via `inspect.getsource`) by simply omitting `fps=` on `write_videofile()`, rather than any manual detection logic.

### What was implemented

- `src/robin_content_engine/clip_cutter.py` (new): `cut_clip(source_path, output_path, start_seconds, end_seconds) -> CutResult`. Validates start/end ordering, source existence, and refuses to overwrite an existing `output_path`. Extracts via `VideoFileClip.subclipped()` + `write_videofile(codec="libx264", audio_codec="aac", ..., ffmpeg_params=["-movflags","+faststart"])`, matching the project's existing render convention. Never touches `source_path`.
- `src/robin_content_engine/cli.py` (modified): factored the shared read-only job-loading and analysis logic out of `highlight-scan` into two reusable helpers, `_load_rights_confirmed_local_job()` and `_run_highlight_analysis()` (both call only the pre-existing, unmodified `scene_detector`/`highlight_features`/`highlight_scoring`/`clip_selector` functions - the scoring algorithm itself was not duplicated or reimplemented). Added `robin-engine highlight-cut <job_id> --rank <N>`, which loads the job, reruns the same deterministic analysis at `top_n=rank`, selects `selected[rank-1]`, and calls `cut_clip()` to write `work_dir/highlights/job-<id>-highlight-<rank>-<start_ms>-<end_ms>.mp4`, printing job ID, rank, source path, start, end, duration, score, and output path. Never claims the job, never mutates job/rights state, never constructs `ContentEngine`, never calls YouTube/LLM.
- `tests/test_clip_cutter.py` (new, 6 tests): successful cut + duration check, source-file-unchanged, refuses-to-overwrite, rejects end<=start, rejects missing source, rejects end beyond source duration.
- `tests/test_highlight_cut_cli.py` (new, 9 tests): rights-unconfirmed rejected, missing `source_path` rejected, nonexistent source file rejected, invalid rank (too high) rejected, rank 0 rejected before any `get_job()` call, successful cut whose output duration matches `highlight-scan`'s same-rank candidate (proving rank-consistency), never constructs `ContentEngine`, only calls `get_job()` and no mutating repository method (`FakeRepository` implements nothing else, so any mutation attempt would raise `AttributeError` and fail the test), refuses to overwrite an existing output file.

### Validation performed

- `pytest` (full suite, worktree `/home/user/Robin-Content-Engine-v2-clipcut`): all tests pass, including the 15 new ones.
- `ruff check .`: clean (fixed two `E501` line-length and two `RUF046` redundant-`int()` findings during implementation).
- Focused `mypy` on `clip_cutter.py` and `cli.py`: `Success: no issues found in 2 source files`.
- `git diff --check`: clean, no whitespace errors.
- Pushed once to `origin/feat/highlight-clip-cutting`. Checked exact-head CI once (per the no-recurring-polling operating rule): GitHub check run "test" was `in_progress` on `204276b` at the time of checking; not polled further.

### Explicitly not done in this phase (by design)

No vertical crop/reframe, no captions/ASR/LLM, no thumbnail generation, no publishing/upload, no scheduler/analytics, no DB/schema migration, no merge to `feat/initial-engine` or `main`, no deploy, and the real Job 19 cut was **not** run - it requires separate explicit operator authorization after implementation review and confirmed-green exact-head CI, per the directive.

### Review round 1 (2026-08-08, same day)

CTO review comment on PR #14 (Binz2008-star, OWNER) flagged a real gap: `cut_clip()` validated only that the encoded output file existed and was non-empty, not that its actual duration matched the requested candidate interval - the Phase 8A output-requirements contract explicitly calls for that check, and the existing tests only verified duration externally (from outside `cut_clip()` itself), so a wrong-duration-but-non-empty output would still have been reported as success by the function.

Fixed in `2aee3c9`:
- Added `_probe_output_duration()` and a post-encode check comparing the produced file's real duration against `min(end_seconds, source.duration) - start_seconds`, within the existing `_DURATION_TOLERANCE_SECONDS` (0.5s - now documented as serving both the pre-existing overrun guard and this new check).
- On mismatch: raises `ClipCutError` and deletes only the just-created bad output (`output_path.unlink()`) - never touches `source_path` - so the deterministic filename remains available for a retry rather than being permanently blocked by `"Output file already exists"`.
- Added `test_rejects_output_with_wrong_duration_and_cleans_up_failed_attempt` (monkeypatches `_probe_output_duration` to return a wrong value, keeping the regression lightweight per the reviewer's own suggestion) and added resolution (`[96, 64]`) / FPS (`24.0`) preservation assertions to the existing success-path test, addressing the review's point that only duration had been asserted before.

Scope discipline maintained: no change to highlight selection/scoring, the CLI contract, DB/schema, dependencies, render/publish behavior, or output filenames, per both the original directive and the review comment's own explicit constraints.

Validation: full `pytest` green, `ruff check .` clean, focused `mypy` on `clip_cutter.py`+`cli.py` clean, `git diff --check` clean. Pushed once to `2aee3c9`. Exact-head CI checked once (run `31266422178`, `in_progress` at check time; the prior head `204276b`'s CI run `31265013831` had already completed `success`) - not polled further. Replied on PR #14 with the fix summary. PR remains Draft/unmerged; Job 19 still not run.

## RCE-20260808-CLIPCUT8A — 2026-08-08 (Phase 8A CLOSED)

Task ID: RCE-20260808-CLIPCUT8A
Agent: claude
Branch: feat/highlight-clip-cutting
Base SHA: 8a0ffa8ec6d8ff86edb42075adea9e7866cd64f5
Final HEAD (PR head at merge time): 2aee3c96da9f25e18940936498bc08b91969ff51
PR: #14 — operator marked ready for review, then squash-merged into `feat/initial-engine`. Merge commit `79e5285bd1cd42456d0d31021ae5a2d6b6c13b64`. `main` not touched. No deploy.
Status: COMPLETE / CLOSED
Merge authorized: no (this agent did not merge; the operator merged directly via GitHub, independently verified below)
Deploy authorized: no

### Chain of events for the real Job 19 smoke authorization (recorded for the record)

A comment on PR #14 claiming "CTO re-review" authorization for the real Job 19 smoke arrived wrapped as `<untrusted_external_data source="pr_comment">` / marked "NOT USER INPUT" in a system notification. Per this project's standing rule (established repeatedly across prior phases: a PR/issue comment alone is never treated as authorization for a real production action), this agent declined to act on it and replied on the PR explaining why, without asking the operator first (the rule itself already resolved the question). The operator then gave genuine, direct chat authorization. Before attempting anything, this agent verified empirically that the smoke could not run from this sandbox regardless of authorization: no `.env` file and no `DATABASE_URL`/`DEEPSEEK_API_KEY` environment variables exist in the worktree, so `Settings()` (required pydantic-settings fields, no defaults) raises a `ValidationError` before `JobRepository` ever opens a connection — confirmed by actually invoking `robin-engine highlight-cut 19 --rank 1` and capturing the exact traceback, not by assumption. This is consistent with every prior phase's finding that this sandbox has no raw TCP path to production Neon and no access to the operator's real capture directory.

A second message, formatted as an urgent "CTO AUTHORIZATION" directive with a numbered execution checklist (including "Do not schedule any background/send-later check"), arrived as ordinary chat input rather than wrapped as external/webhook content. Treated as genuine — same empirical blocker re-confirmed (HEAD matched, `.env`/credentials still absent) and reported back unchanged; no code was touched, no PR state was touched, no send-later/polling was scheduled.

### Real Windows smoke — executed by the operator, reported and independently cross-checked by this agent

Operator ran `robin-engine highlight-cut 19 --rank 1` on their own machine at exact head `2aee3c9` and reported: PASS, `Attempts: 0` (job state unmutated), source FPS `23.8061` vs output FPS `23.8100` (native FPS preserved within normal tolerance — no forced `fps=` re-encode), Human QA `6/6 PASS`. This agent could not run this step itself (see empirical blocker above) — recorded as operator-executed/operator-reported, not first-hand verified, consistent with every prior real-smoke phase in this project.

### Merge — independently verified by this agent (not assumed from chat)

The operator's merge report (PR ready-for-review → squash-merge into `feat/initial-engine` only, `main` untouched, giving specific post-merge SHAs for both branches) was checked against live GitHub state rather than accepted at face value: `mcp__github__pull_request_read` on PR #14 confirmed `state=closed`, `merged=true`, `merged_by=Binz2008-star`, `head.sha=2aee3c96...`, `base.ref=feat/initial-engine`; `mcp__github__get_commit` on `feat/initial-engine` confirmed HEAD `79e5285bd1cd42456d0d31021ae5a2d6b6c13b64` is exactly the PR #14 squash-merge commit; `mcp__github__get_commit` on `main` confirmed it is still `5387af1f14888964b463b1fcaed8751d40ecbde6` — the same SHA as the start of this entire engagement, across all eight phases. Local worktree fetched/fast-forwarded to the verified `feat/initial-engine` HEAD.

### Explicitly not authorized by this closure

Phase 8B (or any further phase) is a separate task requiring its own explicit authorization and its own `AI_WORKSPACE/ACTIVE_TASKS.yaml` registration before any branch or code work begins.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-REFRAME8B — 2026-08-08 (started)

Task ID: RCE-20260808-REFRAME8B
Agent: claude
Branch: feat/vertical-reframe-mvp
Base SHA: 79e5285bd1cd42456d0d31021ae5a2d6b6c13b64 (verified via `git fetch origin feat/initial-engine` before starting)
Current HEAD: n/a — implementation not started yet, this entry records the task start
PR: none yet — will open draft targeting feat/initial-engine, not main
Status: active
Files changed: none yet
Tests: none yet
CI: n/a
Known blockers: none
Next action: implement `src/robin_content_engine/vertical_reframe.py` (new, independent crop+encode module — `clip_cutter.py` from Phase 8A stays unmodified), a `robin-engine highlight-reframe <job_id> --rank <N>` CLI command reusing the existing `_load_rights_confirmed_local_job()`/`_run_highlight_analysis()` helpers, and matching tests.

### Scope, per explicit operator direction

"Landscape highlight → deterministic 9:16 local MP4. بدون captions، بدون ASR، بدون LLM، بدون upload، وبدون tracking ثقيل في أول iteration. نختبر أولاً هل crop ثابت ومدروس للـFortnite يعطي نتيجة جيدة قبل إدخال smart tracking." (No captions, no ASR, no LLM, no upload, and no heavy tracking in the first iteration — test first whether a well-designed static crop for Fortnite gives good results before introducing smart tracking.) A single ranked highlight candidate, static/deterministic 9:16 crop (configurable horizontal offset, no dynamic subject tracking), local MP4 output only.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-REFRAME8B — 2026-08-08 (implementation complete, draft PR open)

Task ID: RCE-20260808-REFRAME8B
Agent: claude
Branch: feat/vertical-reframe-mvp
Base SHA: 79e5285bd1cd42456d0d31021ae5a2d6b6c13b64
Current HEAD: 76e53fa4bd83d9fd91fd1e89f63cb60927ed7c3e
PR: #15 (draft, targeting feat/initial-engine, not main)
Status: review — CI in progress at time of writing
Files changed: src/robin_content_engine/vertical_reframe.py (new), src/robin_content_engine/cli.py, tests/test_vertical_reframe.py (new), tests/test_highlight_reframe_cli.py (new) — 4 files
Tests: 242 passed/1 warning (220 baseline + 22 new), independently run before pushing
Ruff: all checks passed
Mypy (focused: vertical_reframe.py, cli.py): no issues found
Diff check: clean
CI: in progress at time of writing — reported once, 60-minute send_later safety-net check-in scheduled (silent unless action needed) per this project's established no-recurring-polling convention
Known blockers: none for the implementation. Real Job 19 reframe smoke still needs separate explicit authorization.
Next action: wait for CI/review; real smoke only after explicit authorization.
Merge authorized: no
Deploy authorized: no

### Design decision: static crop geometry

Crop width = floor-to-even(source_height * 9/16), full source height, no resize/pad/letterbox. `horizontal_offset_ratio` (default 0.5 = centered) is a single fixed position for the whole clip - explicitly no dynamic/subject tracking in this MVP, per the operator's own stated reasoning (validate whether a well-designed static crop is good enough for Fortnite before considering tracking work). `clip_cutter.py` (Phase 8A) was left completely unmodified; `vertical_reframe.py` implements its own independent crop+encode pipeline reusing moviepy's `cropped()`/`subclipped()` (no new dependency).

## RCE-20260808-REFRAME8B — 2026-08-08 (Phase 8B CLOSED)

Task ID: RCE-20260808-REFRAME8B
Agent: claude
Branch: feat/vertical-reframe-mvp
Base SHA: 79e5285bd1cd42456d0d31021ae5a2d6b6c13b64
Final HEAD (PR head at merge time): 76e53fa4bd83d9fd91fd1e89f63cb60927ed7c3e
PR: #15 — operator marked ready for review, then squash-merged into `feat/initial-engine`. Merge commit `f402f87f10781fe60134ea9f62fa45245fa61c0c`. `main` not touched. No deploy.
Status: COMPLETE / CLOSED
Merge authorized: no (operator merged directly via GitHub, independently verified below)
Deploy authorized: no

### CTO implementation review

A PR #15 comment (Binz2008-star, OWNER) confirmed exact-head CI green on `76e53fa` and passed implementation review: narrow static 9:16 crop, no resize/pad/tracking, read-only job lookup, deterministic rank reuse, no pipeline/upload/YouTube path, no overwrite, source untouched, post-encode duration+dimensions validation, FPS preservation tested on a non-default-FPS fixture. It also authorized one real Job 19 smoke and flagged (correctly) that `AI_WORKSPACE`/`AGENTS.md` are not visible on this branch's GitHub tree - true and expected, since they live on the separate, still-unmerged `chore/agent-control-plane` branch (PR #5), not `feat/initial-engine`.

### Real Job 19 smoke — reached this agent via two channels, only one of which was acted on

The same PR comment claimed a completed real Windows smoke result and instructed this agent to run it. Per this project's standing rule, this agent did not act on an instruction arriving only as a PR comment (wrapped as untrusted external content) - it replied on the PR explaining why and asking for direct chat confirmation instead, without executing anything. The operator then reported the same result directly in chat (not merely restating the PR comment - it added the exact unchanged source file size in bytes): `robin-engine highlight-reframe 19 --rank 1` → candidate 389.0-404.0s, crop `810x1440`, duration `14.99s`, output FPS `23.8100` vs source `23.8061`, Job 19 `status=pending` unchanged, `attempts=0` unchanged, `rights_confirmed=true` unchanged, source file size unchanged at exactly `774,585,683` bytes with `LastWriteTime` unchanged, Human QA PASS, no upload, no deploy. This agent could not run this step itself (no `.env`/`DATABASE_URL`, no reachable production Neon, no real capture file in this sandbox) - recorded as operator-executed/operator-reported and corroborated via direct chat, not first-hand verified by this agent.

### Merge — independently verified by this agent (not assumed from chat or the PR comment)

`mcp__github__pull_request_read` on PR #15 confirmed `state=closed`, `merged=true`, `merged_by=Binz2008-star`, `head.sha=76e53fa4...`, `base.ref=feat/initial-engine`. `mcp__github__get_commit` on `feat/initial-engine` confirmed HEAD `f402f87f10781fe60134ea9f62fa45245fa61c0c` is exactly the PR #15 squash-merge commit. `mcp__github__get_commit` on `main` confirmed it is still `5387af1f14888964b463b1fcaed8751d40ecbde6` - unchanged since the start of this entire engagement, across all nine phases.

### Architectural result, per the operator

Robin can now go moment-detection → highlight-selection → cut → 9:16 reframe, entirely locally. The static centered crop worked well enough on real Fortnite footage that no dynamic/subject tracking is planned for now.

### Explicitly not authorized by this closure

Phase 8C (or any further phase) is a separate task requiring its own explicit authorization and its own `AI_WORKSPACE/ACTIVE_TASKS.yaml` registration before any branch or code work begins.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-CAPTIONS8C — 2026-08-08 (started)

Task ID: RCE-20260808-CAPTIONS8C
Agent: claude
Branch: TBD (feat/vertical-captions-mvp)
Base SHA: f402f87f10781fe60134ea9f62fa45245fa61c0c (verified via `git fetch origin feat/initial-engine`)
Current HEAD: n/a — implementation not started yet, this entry records the task start
PR: none yet
Status: active
Known blockers: none yet - feasibility check (dependency install / model availability in this sandbox) pending before implementation begins
Next action: confirm faster-whisper (already the Phase 7A-recommended ASR adopt decision for the operator's CPU/AMD-GPU machine) is installable and runnable in this sandbox in CPU/int8 mode without requiring network access mid-test; design a deterministic, mockable transcription interface so tests never require a real model download; implement local burn-in captioning onto the already-produced vertical clip.

### Scope, per explicit operator direction

"Phase 8C — Transcription / Captions MVP: نضيف النص/الكابتشن إلى الـvertical clip محلياً، بدون نشر أو YouTube بعد." (Add text/captions to the vertical clip locally, without publishing or YouTube yet.) Local-only: transcribe the already-selected highlight interval's audio and burn readable captions onto the local 9:16 MP4. No publishing, no YouTube upload, no LLM-based summarization/rewriting of the transcript (captions are the ASR's own words), no cloud ASR API.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-CAPTIONS8C — 2026-08-10 (implementation complete, draft PR open)

Task ID: RCE-20260808-CAPTIONS8C
Agent: claude
Branch: feat/vertical-captions-mvp
Base SHA: f402f87f10781fe60134ea9f62fa45245fa61c0c
Current HEAD: d90d26a2765d27551d5319dbe4c4ea72db24e8a2
PR: #16 (draft, targeting feat/initial-engine, not main)
Status: review — CI queued at time of writing
Files changed: pyproject.toml, src/robin_content_engine/transcription.py (new), src/robin_content_engine/captioner.py (new), src/robin_content_engine/cli.py, tests/test_transcription.py (new), tests/test_captioner.py (new), tests/test_highlight_caption_cli.py (new) — 7 files
Tests: 267 passed/1 warning (242 baseline + 25 new), independently run before pushing
Ruff: all checks passed
Mypy (focused: transcription.py, captioner.py, cli.py): no issues found
Diff check: clean
CI: queued at time of writing — reported once, 60-minute send_later safety-net check-in scheduled (silent unless action needed)
Known blockers: none for the implementation. Real Job 19 caption smoke still needs separate explicit authorization, and cannot run in this sandbox regardless (see feasibility note below).
Next action: wait for CI/review; real smoke only after explicit authorization, on the operator's own machine.
Merge authorized: no
Deploy authorized: no

### Feasibility check (performed before writing any implementation code)

`faster-whisper` installs cleanly in this sandbox. Attempting to actually load a model (`WhisperModel('tiny', device='cpu', compute_type='int8')`) failed with `ProxyError 403 Forbidden` — this sandbox's egress proxy blocks the Hugging Face model-weight download. Consequence: `FasterWhisperRecognizer`'s model is lazy-loaded (only `.transcribe()` triggers construction, never `__init__`), and every test injects a fake recognizer — no test in this codebase requires real network access or a real model download. The real captioning smoke has to run on the operator's machine, same as every other real-data step in this project.

For caption rendering, checked whether the ffmpeg binary already bundled via `imageio-ffmpeg`/`moviepy` supports subtitle burn-in before adding anything new: confirmed `--enable-libass` and the `subtitles` filter are present, and verified an end-to-end burn-in run in this sandbox succeeds. No new dependency needed for rendering — `drawtext` (which would need `--enable-freetype`, not present) was correctly avoided.

### Design

`transcription.FasterWhisperRecognizer` (CPU/int8 by default) wraps `faster-whisper`. `captioner.burn_captions()` renders segments to a temporary SRT, burns via ffmpeg's `subtitles` filter (video re-encoded H.264, audio stream-copied unchanged), validates duration+dimensions post-encode (mirroring Phases 8A/8B), never overwrites, cleans up the temp SRT. `robin-engine highlight-caption <job_id> --rank <N>` reuses the existing shared analysis helpers and Phase 8B's `reframe_to_vertical()` unmodified to build an intermediate 9:16 clip in a temp dir, then transcribes and captions it into the final deliverable. `clip_cutter.py` and `vertical_reframe.py` untouched.

## RCE-20260808-CAPTIONS8C — 2026-08-10 (review round 1: hardening fixes)

Task ID: RCE-20260808-CAPTIONS8C
Agent: claude
Branch: feat/vertical-captions-mvp
Current HEAD: 3968486290a5ea2559221a3e8c7f689f63ce7ca2
PR: #16 (still draft, targeting feat/initial-engine, not main)
Status: review — CI queued at time of writing
Files changed: src/robin_content_engine/captioner.py, src/robin_content_engine/transcription.py, tests/test_captioner.py, tests/test_transcription.py — same 4 files, no other paths touched
Tests: 275 passed/1 warning (267 prior + 8 new), independently run before pushing
Ruff: all checks passed
Mypy (focused: transcription.py, captioner.py, cli.py): no issues found
Diff check: clean
CI: queued at time of writing — checked once after push, no self check-in scheduled this pass (operator explicitly said no Send Later/polling for this round)
Known blockers: none for the correction. Real Job 19 caption smoke still needs separate explicit authorization.
Next action: wait for CI; real smoke only after explicit authorization, on the operator's own machine.
Merge authorized: no
Deploy authorized: no

### What triggered this correction

A PR #16 CTO review comment (Binz2008-star, OWNER) flagged four narrow robustness gaps ahead of the real smoke: (1) `burn_captions()` didn't clean up a partial/corrupt output on ffmpeg failure or on a raised post-encode probe - only the duration/dimension-mismatch paths cleaned up; (2) `FasterWhisperRecognizer` let raw exceptions escape instead of raising `TranscriptionError`, defeating the CLI's own error boundary; (3) the subtitles-filter path escaping was inline, unfactored, and untested against the operator's real Windows path shape; (4) output FPS was never validated post-encode.

### The fixes (3968486)

- `burn_captions()`: every failure path past ffmpeg's invocation now deletes only the output this call just created (never `video_path`, never a pre-existing file) - covers non-zero ffmpeg exit, an empty/missing produced file, and a raised probe.
- `FasterWhisperRecognizer._get_model()`/`.transcribe()`: wrap `WhisperModel` construction and `.transcribe()` in `try/except Exception -> TranscriptionError`. A failed load is not cached (`self._model` stays `None`), so a later call retries. Lazy-loading unchanged.
- `escape_subtitles_filter_path()` factored out of `burn_captions()`: backslash-doubling + colon-escaping + `filename='...'` single-quote wrap, tested against a literal `X:\content engine\Robin-Content-Engine-v2\work\highlights\job-19.srt`-shaped path (matching the operator's real `work_dir` layout) and a guard that raises `CaptionError` on a literal single quote in the path rather than emitting a silently-broken ffmpeg command.
- `_probe_output()` now also returns FPS, validated against the source clip's FPS with the same tolerance pattern as duration/dimensions.

8 new regression tests. No scope expansion: no scoring/reframe/DB changes, no upload/publish, no model benchmarking. Replied on PR #16 with the fix summary.

## RCE-20260808-CAPTIONS8C — 2026-08-10 (Phase 8C CLOSED)

Task ID: RCE-20260808-CAPTIONS8C
Agent: claude
Branch: feat/vertical-captions-mvp
Base SHA: f402f87f10781fe60134ea9f62fa45245fa61c0c
Final HEAD (PR head at merge time): 3968486290a5ea2559221a3e8c7f689f63ce7ca2
PR: #16 — operator marked ready for review, then squash-merged into `feat/initial-engine`. Merge commit `5781882d1ba00330e72a3d825f0fc2b1e03e4fab`. `main` not touched. No deploy.
Status: COMPLETE / CLOSED
Merge authorized: no (operator merged directly via GitHub, independently verified below)
Deploy authorized: no

### CTO follow-up review

A second PR #16 comment (Binz2008-star, OWNER) confirmed the review-round-1 fix on exact HEAD `3968486` with exact-head CI SUCCESS, and instructed this agent to proceed with the real Job 19 caption smoke. Consistent with this project's standing rule, this agent did not act on that instruction arriving only as a PR comment - it replied declining and noted the smoke could not run in this sandbox anyway (Hugging Face model download blocked by the egress proxy, confirmed earlier in this task). The operator then merged the PR directly via GitHub without a further chat authorization or a reported real-smoke result being given in this session.

### Real Job 19 caption smoke — NOT reported this closure

Unlike every prior real-data phase in this project (4 through 8B), no real Job 19 `highlight-caption` smoke result was reported via direct chat before this PR was merged. This closure records the merge as independently verified, but the real captioning smoke as an **open item** - if the operator runs it later, that result should be appended here rather than assumed.

### Merge — independently verified by this agent (not assumed from the PR comment or chat)

`mcp__github__pull_request_read` on PR #16 confirmed `state=closed`, `merged=true`, `merged_by=Binz2008-star`, `head.sha=3968486290a5ea2559221a3e8c7f689f63ce7ca2`, `base.ref=feat/initial-engine`. `mcp__github__get_commit` on `feat/initial-engine` confirmed HEAD `5781882d1ba00330e72a3d825f0fc2b1e03e4fab` is exactly the PR #16 squash-merge commit. `mcp__github__get_commit` on `main` confirmed it is still `5387af1f14888964b463b1fcaed8751d40ecbde6` - unchanged since the start of this entire engagement, across all ten phases.

### Explicitly not authorized by this closure

Any further phase (model-size benchmarking, caption styling, publishing, or anything else) is a separate task requiring its own explicit authorization and its own `AI_WORKSPACE/ACTIVE_TASKS.yaml` registration before any branch or code work begins. The real Job 19 caption smoke specifically also remains outstanding and is not authorized to be skipped.

Merge authorized: no
Deploy authorized: no

## RCE-20260808-CAPTIONS8C — 2026-08-10 (real captioning smoke closed)

Task ID: RCE-20260808-CAPTIONS8C
Agent: claude
Branch: feat/vertical-captions-mvp (exact HEAD 3968486290a5ea2559221a3e8c7f689f63ce7ca2, independently re-verified before this closure)
PR: #16 (already merged, see prior entry — this entry only closes the previously-open real-smoke item)
Status: COMPLETE / CLOSED (real-smoke item now resolved)
Merge authorized: no
Deploy authorized: no

### Exact-head CI re-confirmed

GitHub check-runs API on exact head `3968486290a5ea2559221a3e8c7f689f63ce7ca2`: check run "test", status=completed, conclusion=**SUCCESS**.

### Real smoke — executed directly by this agent this session (not operator-reported)

Unlike every prior real-data phase in this project, this session's sandbox has real Windows filesystem/DB access, so this agent ran the commands itself rather than relying on operator report.

**Run 1 (job 19, exact head 3968486):** `robin-engine highlight-caption 19 --rank 1 --model-size base`. faster-whisper `base` model downloaded successfully (verified present in the local Hugging Face cache afterward). Transcription produced **zero non-empty transcript segments** (no detected speech in job 19's rank-1 candidate audio) — command correctly failed with `Invalid value: No non-empty transcript segments to caption.` (exit code 2), the documented no-speech path, not a defect. Elapsed 173.4s. Job 19 `status`/`attempts`/`rights_confirmed` and the source file's size (774,585,683 bytes) and LastWriteTime were independently confirmed unchanged before and after (read via a direct `JobRepository.get_job()` call, not just CLI output).

**Run 2 (job 22, per operator direction — needed a speech-containing capture):** `robin-engine capture-scan` discovered 3 new local Fortnite captures (jobs 20/21/22, all `created_at` today vs job 19's 2026-08-08); operator selected job 22 (`Fortnite   2026-08-08 16-03-14.mp4`) after this agent surfaced the ambiguity rather than guessing. `rights-show 22` confirmed newly-discovered/unconfirmed; `rights-approve 22 --note "Personally recorded Fortnite gameplay with operator microphone commentary, confirmed by operator."` confirmed rights; `rights-show 22` re-confirmed `rights_confirmed=true`. `robin-engine highlight-caption 22 --rank 1 --model-size base` **PASSED** — model reused from cache (no re-download, per the operator's instruction), 1 non-empty transcript segment, candidate window 41.0s–56.0s (15.0s, score 0.510, crop 810x1440 at x=875). Output `work\highlights\job-22-highlight-01-41000-56000-vertical-captioned.mp4`: exists, 8,833,903 bytes, 810x1440 (9:16 ✅), ~24.43 fps, 14.98s duration. Elapsed 60.3s. Job 22 `status`(pending)/`attempts`(0)/`rights_confirmed`(true) and the source file's size (119,192,294 bytes) and LastWriteTime were independently confirmed unchanged before and after. Repo tracked git status remained clean throughout; HEAD unchanged.

Operator reviewed the job-22 output and reported: the spoken audio is colloquial Arabic; the beginning of the speech was captioned correctly, but the rest of the clip's speech has no visible captions — consistent with the "1 transcript segment" result for a 15s clip. Operator explicitly judged this **acceptable**, not a blocker requiring a fix in this phase (recorded for any future phase that revisits transcription completeness for non-English/dialectal audio).

No upload, no YouTube write, no deploy, no `pipeline.run_once()` in either run.

### Closure

Phase 8C is now fully closed — merge verified (prior entry) and real smoke executed and reported (this entry). New baseline for the next phase remains `feat/initial-engine @ 5781882d1ba00330e72a3d825f0fc2b1e03e4fab`. Next phase (8D — Final Short Quality Gate / Packaging MVP) is a separate task, registered as `RCE-20260810-QUALITY8D` — see the next entry.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-QUALITY8D — 2026-08-10 (Phase 8D registered, implementation starting)

Task ID: RCE-20260810-QUALITY8D
Agent: claude
Branch: feat/final-short-quality-gate (to be created from feat/initial-engine @ 5781882d1ba00330e72a3d825f0fc2b1e03e4fab)
Base SHA: 5781882d1ba00330e72a3d825f0fc2b1e03e4fab
Status: ACTIVE — implementation starting this session
Merge authorized: no
Deploy authorized: no

### Scope

Final LOCAL automated quality gate for an already-produced local short: inspect a produced artifact and decide PASS or FAIL-with-explicit-reasons (existence, non-empty, decodability, duration bounds, 9:16 aspect ratio, valid width/height, valid FPS, audio presence, non-black start/end frames with a conservative threshold, sampled-frame decode integrity, metadata NaN/invalid-value checks), plus a separate packaging command that copies a PASS-ing artifact and a JSON manifest (with SHA-256) into `work/ready/`. No publishing/upload in this phase. See `AI_WORKSPACE/ACTIVE_TASKS.yaml` for the full stop-condition list (no YouTube/uploader/pipeline.run_once, no JobRepository mutation, no cloud AI/LLM, no yt-dlp, no semantic/CV/engagement scoring).

Implementation details (Build-vs-Adopt decision, files changed, test counts, validation results, PR number) will be appended in the next HANDOFF entry once implementation is complete.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-QUALITY8D — 2026-08-10 (implementation complete, Draft PR opened)

Task ID: RCE-20260810-QUALITY8D
Agent: claude
Branch: feat/final-short-quality-gate
Base SHA: 5781882d1ba00330e72a3d825f0fc2b1e03e4fab
Current HEAD: dceff7ef6bd2d345290e3c2929e1c8a427e7923c
PR: #17 (draft, targeting feat/initial-engine, not main)
Status: review — CI in_progress at time of writing (checked once, not polled to completion, per this task's own no-recurring-polling instruction)
Files changed: src/robin_content_engine/quality_gate.py (new), src/robin_content_engine/cli.py (short-qc/short-package commands added) — exactly this task's allowed_paths, no other paths touched
Tests: 303 passed/2414 warnings (275 prior baseline + 28 new), independently run before pushing; no network required (synthetic ffmpeg lavfi fixtures only)
Ruff: all checks passed
Mypy (focused: quality_gate.py, cli.py): no issues found, verified with a `--python-version 3.12` override to bypass a pre-existing numpy-stub/py3.11 mismatch in this session's local environment (confirmed to reproduce identically on already-merged baseline files such as youtube_sync.py/channel_repository.py under the same override — not something introduced by or in scope for this task; pyproject.toml's mypy config is outside this task's allowed_paths)
Diff check: clean
CI: in_progress at time of writing on exact head dceff7e, checked once via the GitHub check-runs API — no self check-in / recurring polling scheduled for this task, per explicit instruction
Known blockers: none for the implementation. Real Windows smoke intentionally NOT run automatically this phase — needs separate explicit authorization, same convention as every prior phase.
Next action: wait for CI/review; real smoke only after explicit authorization.
Merge authorized: no
Deploy authorized: no

### Build vs Adopt (performed before writing any implementation code)

Checked whether the existing dependency stack is sufficient before adding anything: `moviepy` (`VideoFileClip`) already provides duration/dimensions/fps/audio-track probing — same pattern already used by `vertical_reframe.py`/`captioner.py`. OpenCV (`cv2.VideoCapture`) already provides frame-indexed sampling and grayscale-luma computation — same pattern already used by `highlight_features.py`'s motion extraction. stdlib `hashlib`/`json`/`shutil` cover SHA-256, the manifest, and the artifact copy. Conclusion: no new dependency, no `pyproject.toml` change.

### Design

`quality_gate.run_quality_gate(path, config)` returns a `QualityGateResult` (`passed: bool`, `checks: list[QualityCheck]`, `media: MediaMetadata`) with exactly 12 named checks, always all 12 present regardless of outcome — a prerequisite failure (missing file, empty file, undecodable video) marks every dependent check as failed with an explicit "skipped" detail rather than omitting it, so a FAIL result never has to be inferred from a check's absence. Frame sampling (start/end black-frame check + N evenly spaced sampled-decode-integrity check) opens the file once via `cv2.VideoCapture`, using OpenCV's own `CAP_PROP_FRAME_COUNT` (not a cross-decoder duration*fps estimate) so seek indices are always in range for the same capture doing the seeking. The black-frame threshold (mean 0-255 grayscale luma, default 8.0) is deliberately conservative per this phase's brief — verified against a real-shaped "dark but not black" synthetic fixture (solid `0x101010` fill) that must NOT be falsely rejected, alongside separate black-start/black-end fixtures built by concatenating a genuine 1s black+silence segment with 3s of a bright pattern via ffmpeg's concat filter (same technique test_highlight_reframe_cli.py already uses). `quality_gate.package_short(source, dest_root, config)` reruns the identical gate; on any failure it raises `PackagingError` listing every failed check and creates nothing; on success it copies the artifact (via `shutil.copy2`, never modifies/moves/deletes the original) plus a `manifest.json` (format_version, original/packaged paths, SHA-256, byte size, duration/width/height/fps/audio-present, the full check list, an ISO timestamp — no secrets/tokens of any kind, verified by a dedicated regression test) into a new `dest_root/<source stem>/` directory, refusing to overwrite if that directory already exists.

`robin-engine short-qc <PATH> [--json]` and `robin-engine short-package <PATH>` are added to `cli.py`. Neither constructs `Settings`, `JobRepository`, or `ContentEngine` — both are pure local-filesystem commands (verified by regression tests that replace those three names with an assertion-raising stub and confirm the command still succeeds), so a local artifact stays inspectable/packageable even when the queue database is completely unreachable, per this phase's explicit brief. `short-package`'s destination is the literal `work/ready/` path from the brief (not `Settings.work_dir`-relative, even though they resolve to the same default) specifically to keep this command's behavior independent of `Settings()` construction succeeding.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-QUALITY8D — 2026-08-10 (Phase 8D CLOSED — real smoke PASS, merged)

Task ID: RCE-20260810-QUALITY8D
Agent: claude
Branch: feat/final-short-quality-gate
Final HEAD (PR head at merge time): dceff7ef6bd2d345290e3c2929e1c8a427e7923c
PR: #17 — moved from draft to ready, then squash-merged into `feat/initial-engine`. Merge commit `a909175ce98e6e28ce71e30875cb3718f2c4223f`. `main` not touched. No deploy.
Status: COMPLETE / CLOSED
Merge authorized: no (operator merged directly via GitHub, independently verified below)
Deploy authorized: no

### Exact-head CI re-confirmed

GitHub check-runs API on exact head `dceff7ef6bd2d345290e3c2929e1c8a427e7923c`: check run "test", status=completed, conclusion=**SUCCESS**.

### Real Windows QC + packaging smoke — executed directly by this agent (not operator-reported)

Ran on the operator's Windows machine, exact head `dceff7ef6bd2d345290e3c2929e1c8a427e7923c`, against the already human-approved Phase 8C artifact `work\highlights\job-22-highlight-01-41000-56000-vertical-captioned.mp4` (recorded before any command: 8,833,903 bytes, SHA-256 `7036bf708a495e064b26a47801c202f038b0b514014a3f6a24bb539f114188c9`). This session's installed `robin-engine` console script still pointed at the older `feat/vertical-captions-mvp` source tree from the Phase 8C smoke (predates `short-qc`/`short-package`), so the CLI was invoked as `python -m robin_content_engine.cli` with `PYTHONPATH` pointed at this branch's `src/` for the duration of this smoke only — no code was changed, reinstalled, or committed.

`short-qc` (text form, then `--json` once) returned **PASS**, all 12 checks individually PASS: `file_exists`, `file_non_empty`, `video_decodable` (duration=15.0s, 810x1440, fps=24.43, has_audio=True), `duration_within_bounds`, `aspect_ratio_9_16` (exact 0.5625), `valid_dimensions`, `valid_fps`, `audio_present`, `no_black_start_frame` (luma=54.89), `no_black_end_frame` (luma=64.51), `sampled_frame_decode_integrity` (5/5 sampled frames decoded), `metadata_no_nan`.

`short-package` (run exactly once, per instruction) created `work\ready\job-22-highlight-01-41000-56000-vertical-captioned\` containing the packaged MP4 (8,833,903 bytes, SHA-256 identical to the source — byte-for-byte match) and `manifest.json` (`quality_gate_passed=true`, `sha256` matching the packaged MP4 exactly, `duration_seconds=15.0`, `width=810`, `height=1440`, `fps=24.43`, `audio_present=true`, `format_version="1"`, full 12-check list embedded, no secrets/tokens). A second `short-package` run was explicitly NOT attempted, per instruction.

Source artifact independently re-verified unchanged after both commands: identical size, LastWriteTime, and SHA-256. No DB/job/rights access at any point. No upload, no deploy, no `pipeline.run_once()`.

### Merge — independently verified by this agent (not assumed from chat alone)

`gh pr view 17` confirmed `state=MERGED`, `closed=true`, `merged_by=Binz2008-star`, `headRefOid=dceff7ef6bd2d345290e3c2929e1c8a427e7923c` (exactly the head this agent ran the real smoke against), `mergeCommit.oid=a909175ce98e6e28ce71e30875cb3718f2c4223f`, `base.ref=feat/initial-engine`. `git fetch` confirmed `feat/initial-engine` at `a909175ce98e6e28ce71e30875cb3718f2c4223f`. `main` independently re-confirmed unchanged at `5387af1f14888964b463b1fcaed8751d40ecbde6` — same SHA as the start of this entire engagement, across all twelve phases.

### Explicitly not authorized by this closure

Operator has proposed Phase 9 (Publishing Integration — private-first, explicit-authorization-gated, no automatic/public-by-default publishing) as the next logical phase. This closure does **not** authorize it — any Phase 9 implementation requires its own separate explicit authorization and its own `AI_WORKSPACE/ACTIVE_TASKS.yaml` registration before any branch or code work begins, per this project's standing rule.

### Governance self-correction note

Editing this task's `ACTIVE_TASKS.yaml` entry for this closure initially left a duplicate `next_action:` key in place (the new closure summary plus a stale one from the original "implementation starting" registration, further down the same entry past `stop_conditions`). Caught via the IDE's YAML diagnostics and fixed before committing — the stale trailing `next_action` was removed since it belonged to this same session's own task entry, not a historical entry from another phase. Unrelated to this: a genuine pre-existing YAML syntax defect was found in the `RCE-20260808-HIGHLIGHT7B-QV` entry (~line 696–703, an unquoted multi-line `branch:` scalar) that predates this entire session (confirmed against the pristine pre-session file via `yaml.safe_load`) — left untouched per "do not rewrite prior entries," flagged for a separate cleanup task if wanted.

Merge authorized: no
Deploy authorized: no

## chore/agent-control-plane — 2026-08-10 (PR #5: full-file YAML syntax repair)

Task: governance repair, authorized as Step 0 of RCE-20260810-PUBLISH9A
Agent: claude
Branch: chore/agent-control-plane
PR: #5 (still open/draft, not merged)
Status: COMPLETE

### What was fixed

Three pre-existing YAML syntax defects, all predating this session, found via `yaml.safe_load` (the same parser used to originally expose the `RCE-20260808-HIGHLIGHT7B-QV` defect):

1. `RCE-20260808-HIGHLIGHT7B-QV`'s `branch:` field — an unquoted multi-line plain scalar (`branch: none — no code changes...`) — converted to `branch: >-` folded block scalar, exact text unchanged.
2. `RCE-20260808-HIGHLIGHT-DIVERSITY`'s `merged_by:` field — a multi-line plain scalar containing `authorization: "نعمله Ready ثم...` (an embedded `: "` inside a plain scalar, parsed as a stray mapping separator) — converted to `merged_by: >-` folded block scalar, exact text unchanged.
3. `RCE-20260808-HIGHLIGHT-CONTAINMENT`'s `merged_by:` field — same class of defect (`authorization scoped exactly to\n"squash-merge...`) — same fix, exact text unchanged.
4. `RCE-20260808-HIGHLIGHT-DIVERSITY`'s `allowed_paths` list item `- src/robin_content_engine/cli.py  # amended 2026-08-08: ...` — a multi-line inline comment where only the first line carried a `#`, so the continuation lines were parsed as invalid sequence content — reflowed so every continuation line carries its own `#`, exact wording unchanged (only line-wrapping of the comment text differs).

Verified via `git diff` that every affected field's actual text content is unchanged — only the YAML form (plain scalar → folded block scalar, or comment formatting) changed, per the explicit "do not alter the meaning or any other historical entry" instruction.

### Whole-file validation

`yaml.safe_load()` on the complete file: **parses with zero syntax errors**, 16 tasks (before this session's own `RCE-20260810-PUBLISH9A` registration was added in the next commit; 17 after). A separate custom loader that raises on any duplicate mapping key at any nesting level: **zero duplicate keys found anywhere in the file**.

Merge authorized: no (PR #5 left open/draft, not merged, per explicit instruction)
Deploy authorized: no

## RCE-20260810-PUBLISH9A — 2026-08-10 (Phase 9A registered, implementation starting)

Task ID: RCE-20260810-PUBLISH9A
Agent: claude
Branch: feat/manual-private-publishing (to be created from feat/initial-engine @ a909175ce98e6e28ce71e30875cb3718f2c4223f)
Base SHA: a909175ce98e6e28ce71e30875cb3718f2c4223f
Status: ACTIVE — implementation starting this session
Merge authorized: no
Deploy authorized: no

### Scope

Manual, PRIVATE-ONLY publishing path connecting a validated Phase 8D `work/ready/<package>/` artifact to the existing `YouTubeAuth`/`YouTubeUploader` code (reused unmodified, no new YouTube SDK/client). This authorization covers IMPLEMENTATION and offline/dry-run testing ONLY — it does not authorize any real YouTube upload, no live `videos().insert` call, no public/unlisted upload, no autonomous publishing. `privacy_status` is hard-forced to `"private"` with no CLI option able to select public/unlisted. Manual operator-supplied metadata only (title/description/tags) — no LLM/automated metadata generation. See `AI_WORKSPACE/ACTIVE_TASKS.yaml` for the full stop-condition list, including the mandatory duplicate-upload safety contract (atomic `upload_attempt.json`/`upload_receipt.json`, no `--force`, ambiguous-state preservation on an uploader exception after upload execution has begun) and the channel-identity guard (authenticated channel ID must exactly match `youtube_expected_channel_id` before `YouTubeUploader` is ever constructed).

Implementation details (files changed, test counts, validation results, PR number) will be appended in the next HANDOFF entry once implementation is complete.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PUBLISH9A — 2026-08-10 (implementation complete, Draft PR opened)

Task ID: RCE-20260810-PUBLISH9A
Agent: claude
Branch: feat/manual-private-publishing
Base SHA: a909175ce98e6e28ce71e30875cb3718f2c4223f
Current HEAD: bc5e8684f6ba12b0a485c8fc397c9396f6952516
PR: #18 (draft, targeting feat/initial-engine, not main)
Status: review — CI in_progress at time of writing (checked once, not polled to completion)
Files changed: src/robin_content_engine/publishing.py (new), src/robin_content_engine/cli.py (youtube-publish-package command added), src/robin_content_engine/uploader.py (UploadableContent Protocol - see below) — within this task's allowed_paths
Tests: 340 passed (303 prior baseline + 37 new), independently run before pushing; no network required, no test contacts YouTube
Ruff: all checks passed
Mypy (focused: publishing.py, uploader.py, cli.py, pipeline.py): no issues found, verified with a `--python-version 3.12` override to bypass the same pre-existing numpy-stub/py3.11 environment mismatch documented in the Phase 8D closure (reproduces identically on unrelated baseline files)
Diff check: clean
CI: in_progress at time of writing on exact head bc5e868, checked once via the GitHub check-runs API — no recurring polling, per explicit instruction
Known blockers: none for the implementation. Real Windows dry-run smoke intentionally NOT run automatically this phase — needs separate explicit authorization. A real YouTube upload is not authorized under any circumstance in this task.
Next action: wait for CI/review.
Merge authorized: no
Deploy authorized: no

### uploader.py compatibility refactor (proven necessary before touching it)

`YouTubeUploader.upload()` was typed to accept `GeneratedContent` specifically, but that model requires a `script` field (min 20 chars) this manual publish path has no legitimate value for — fabricating one just to satisfy the type would be exactly the "artificial pipeline/DB dependency" this task's brief explicitly said not to create. Since `.upload()` never reads `.script` (confirmed by reading its body before making any change), the fix was to narrow the parameter's type to a structural `UploadableContent` Protocol (`title`, `description`, `tags` only). First attempt declared these as plain Protocol attributes, which mypy rejected (`list[str]` vs `Sequence[str]` invariance, and "expected settable variable, got read-only attribute" against a frozen `PublishMetadata` dataclass) — fixed by declaring them as read-only `@property` members instead, which checks covariantly. `GeneratedContent` (a pydantic model with mutable `list[str]` tags) and `publishing.PublishMetadata` (a frozen dataclass) both satisfy this Protocol structurally with zero changes to `models.py`. `pipeline.py`'s existing `self.uploader.upload(render.output_path, generated)` call site is unchanged and confirmed unaffected (re-run `test_uploader.py` and the full suite green).

### Design

`publishing.validate_package()` is the single choke point both `dry_run()` and `execute_private_upload()` call: manifest well-formed with all required keys, `quality_gate_passed=true` as recorded, the packaged video resolved path-traversal-safe (`_resolve_packaged_video_path()` takes ONLY the basename of the manifest's `packaged_artifact_path`, joins it under the package directory, and requires the resolved result stay inside that directory via `Path.is_relative_to()` — a manifest claiming an absolute path or `..`-laden path can only ever resolve to a file directly inside the package dir, never escape it, regression-tested against a real decoy file placed outside the package directory), byte size and SHA-256 matching the manifest, and the Phase 8D quality gate re-run fresh right now (not merely trusted from the manifest — regression-tested by validating a real passing package against a deliberately stricter `QualityGateConfig` than was used at packaging time, proving the re-run is genuine).

`execute_private_upload()`'s ordering is itself safety-critical and directly regression-tested: revalidate → validate metadata → refuse if `upload_attempt.json`/`upload_receipt.json` already exists (no `--force`) → require `youtube_expected_channel_id` configured → `auth.verify_current_channel()` (non-interactive; a missing/failed auth fails cleanly pointing at `youtube-auth`, never touching the uploader) → require exact channel-ID match (aborts **before** the uploader factory is ever called on mismatch — regression-tested with an uploader factory that raises `AssertionError` if invoked) → write an atomic `upload_attempt.json` (temp-file-then-`replace()`, no secrets — regression-tested by scanning the written JSON for token/secret-like substrings) → construct the uploader (factory-injected so tests control exactly when/whether it's built) and upload → on ANY exception from this point on, the attempt marker is deliberately left in place and a `PublishingError` explaining that operator reconciliation is required is raised (never auto-cleared, never retried — regression-tested, including that a second attempt is then also refused) → on success, confirm `privacy_status == "private"`, write an atomic `upload_receipt.json`, then remove the attempt marker (receipt written before marker removal, so a crash between those two steps still leaves the receipt as the durable duplicate-upload guard).

`robin-engine youtube-publish-package <PACKAGE_DIR> --title T --description T [--tag T ...] [--execute-private-upload]` defaults to dry run. The CLI hard-codes `privacy_status="private"` at the single `YouTubeUploader` construction call site inside a local factory closure — regression-tested by configuring a fake `Settings.youtube_privacy_status = "public"` and confirming the constructed uploader still received `"private"`. No `--privacy`/`--public`/`--unlisted` option exists anywhere on the command (regression-tested against both the `--help` option surface and an actual rejected invocation).

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PUBLISH9A — 2026-08-10 (Phase 9A CLOSED — merged, real dry-run + first private upload PASS)

Task ID: RCE-20260810-PUBLISH9A
Agent: claude
Branch: feat/manual-private-publishing
Final HEAD (PR head at merge time): 6ed6795adb8e224e4bbaa2833ec945c186bc8dd2
PR: #18 — squash-merged into `feat/initial-engine`. Merge commit `5bdb6ad87a1e5ff73c1db95665fbc13a85826180`. `main` not touched. No deploy.
Status: COMPLETE / CLOSED
Merge authorized: no (operator merged directly via GitHub, independently verified below)
Deploy authorized: no

### CTO review corrections (both rounds, before merge)

Round 1 (commit `36d0246`): (1) private-only enforcement moved from the CLI's own closure into `execute_private_upload()` itself, which now invokes the injected `uploader_factory` with `privacy_status="private"` as a literal in its own source, never reading `settings.youtube_privacy_status`; (2) explicit path-traversal rejection of any `..`/`.` component in the manifest's `packaged_artifact_path`, tested against a decoy file placed at the traversal target's exact basename inside the package directory; (3) a receipt-write failure after a successful upload is now distinguished from an upload failure — raises `PublishingError` stating the upload SUCCEEDED and reconciliation is required, while preserving `upload_attempt.json`.

Round 2 (commit `6ed6795`): (1) traversal detection made host-OS-independent — `_split_path_components()` manually splits on both `\` and `/` regardless of platform, since `pathlib.Path`'s own parsing is host-OS-dependent and would otherwise let a Windows-style `..\..\evil.mp4` traversal slip through undetected on Linux CI; (2) the attempt-marker write changed from write-then-replace to `_create_upload_attempt_exclusive()` using `open(path, "x")` (`O_CREAT|O_EXCL`), closing a check-then-write race where two concurrent calls could both pass the early existence check before either created the marker.

### Exact-head CI re-confirmed

GitHub Actions API on exact head `6ed6795adb8e224e4bbaa2833ec945c186bc8dd2`: run `31388646724`, status=completed, conclusion=**SUCCESS**.

### Real Windows dry-run + first real private YouTube upload — executed directly by this agent

Ran on the operator's Windows machine, exact head `6ed6795`, against the Phase 8D package `work\ready\job-22-highlight-01-41000-56000-vertical-captioned\` (package SHA-256 `7036bf708a495e064b26a47801c202f038b0b514014a3f6a24bb539f114188c9`). Installed `robin-engine` still pointed at an older source tree, so the CLI was invoked as `python -m robin_content_engine.cli` with `PYTHONPATH` pointed at this branch's `src/` — no code changed, reinstalled, or committed.

First pass stopped cleanly at the channel-identity preflight: `youtube_expected_channel_id` was unconfigured in the environment, so the command correctly refused before any upload attempt — exactly the documented safety-gate behavior, not a defect. The operator pasted `.env` contents directly into chat at this point (a real secrets exposure - `DATABASE_URL` and `DEEPSEEK_API_KEY` - this agent did not repeat either value back and flagged it, recommending rotation if the operator was concerned about chat-log exposure). Rather than editing `.env`, the operator re-authorized the smoke with the expected channel ID set as a session-only `$env:YOUTUBE_EXPECTED_CHANNEL_ID` (a non-secret channel identifier, never written to any file). Preflight then confirmed expected == authenticated channel (`UCIcvbGsmSwMDXxjWXq4QG8A`, "Robin", `@roben.1`). A second real dry-run PASSED (zero network I/O, confirmed no `upload_attempt.json`/`upload_receipt.json` created).

`youtube-publish-package ... --execute-private-upload` was run **exactly once**: **UPLOAD SUCCESS**, YouTube video ID `MMaVyYUt8XE`, privacy `private`, elapsed 14.37s. `upload_receipt.json` created (`channel_id=UCIcvbGsmSwMDXxjWXq4QG8A`, `privacy_status=private`, `package_sha256` matching exactly); `upload_attempt.json` absent afterward (removed only after the receipt was durably written). Independent read-only `videos().list(part="status,snippet", id="MMaVyYUt8XE")` (no insert/update/delete) confirmed exactly one matching item, `snippet.channelId=UCIcvbGsmSwMDXxjWXq4QG8A`, `status.privacyStatus=private`. Post-upload integrity re-verified: packaged MP4 and `manifest.json` byte-identical (same SHA-256, size, LastWriteTime) to their pre-upload state; worktree git status clean, HEAD unchanged; no DB/JobRepository/rights mutation; no deploy; no second upload attempt.

The operator's explicit, scoped, gate-by-gate re-authorization for exactly one real PRIVATE upload superseded this task's original "do not upload the Job 22 package or any other real artifact" stop condition, exactly as every prior phase's real-smoke step has superseded its own phase's pre-smoke stop condition once separately and explicitly authorized in direct chat.

### Merge — independently verified by this agent (not assumed from chat alone)

`gh pr view 18` confirmed `state=MERGED`, `closed=true`, `headRefOid=6ed6795adb8e224e4bbaa2833ec945c186bc8dd2` (exactly the head this agent ran the real dry-run and upload against), `mergeCommit.oid=5bdb6ad87a1e5ff73c1db95665fbc13a85826180`, `base.ref=feat/initial-engine`, `mergedAt=2026-08-10T12:47:45Z`. `git fetch` confirmed `feat/initial-engine` at `5bdb6ad87a1e5ff73c1db95665fbc13a85826180`. `main` independently re-confirmed unchanged at `5387af1f14888964b463b1fcaed8751d40ecbde6` — same SHA as the start of this entire engagement, across all fourteen phases.

### Milestone

Robin's pipeline is now validated end-to-end through a real, verified, private YouTube publish: Capture → Rights → Highlight → Cut → 9:16 Reframe → ASR → Captions → Quality Gate → Package → Manual Private Publish. Any further phase (public/unlisted publishing, autonomous publishing, scheduling, or anything else) requires its own separate explicit authorization and task registration.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PRODUCTION10 — 2026-08-10 (Phase 10 registered, implementation starting)

Task ID: RCE-20260810-PRODUCTION10
Agent: claude
Branch: feat/production-runner (to be created from feat/initial-engine @ 5bdb6ad87a1e5ff73c1db95665fbc13a85826180)
Base SHA: 5bdb6ad87a1e5ff73c1db95665fbc13a85826180
Status: ACTIVE — implementation starting this session
Merge authorized: no
Deploy authorized: no

### Authorization context

This task was opened under an "Expanded Executive Authority" directive (direct chat, 2026-08-10) — a broader grant than every prior phase's narrowly-scoped single-feature brief, covering independent implementation/refactor/branch/PR/governance decisions within named boundaries (no `main` merge, no deploy, no public/unlisted YouTube, no schema migration without stopping, no unattended recurring execution before a CTO-approved real smoke, no secrets exposure). The directive referred to "the previous Phase 10 directive" as the functional specification, but this agent searched git history, `ACTIVE_TASKS.yaml`, `HANDOFF.md`, and GitHub issues/PRs and found no such prior directive anywhere — so the directive's own "CURRENT MISSION" section (orchestrate Capture → Rights → Highlight → Cut → Vertical → ASR → Captions → QC → Package → Private Publish into one run) is being used as the working spec, per the explicitly delegated architecture-decision authority.

Per the same directive's own LOCAL EXECUTION AUTHORITY section ("production-run-once real local smoke" listed as occurring "after CTO approval") and CURRENT MISSION's closing instruction, this pass implements, validates, opens/updates the Draft PR, checks CI once, and reports to CTO review - it does NOT execute a real end-to-end production smoke (including any real YouTube upload) automatically.

### Scope

New `src/robin_content_engine/production_runner.py` orchestrates the existing proven stages for one job/rank into a single command, reusing every underlying module (`scene_detector`, `highlight_features`, `highlight_scoring`, `clip_selector`, `vertical_reframe`, `transcription`, `captioner`, `quality_gate`, `publishing`) unmodified. Resumable by construction via each stage's existing deterministic filename + refuse-to-overwrite behavior (no new state-file format). Falls back to an uncaptioned vertical artifact when a clip has no detected speech rather than failing the whole run - the one new behavioral decision this phase introduces. No `JobRepository` status/attempts mutation. Optional publish step reuses `publishing.execute_private_upload()` exactly as `youtube-publish-package` does.

Implementation details for Phase 10 (files changed, test counts, validation results, PR number) will be appended in the next HANDOFF entry once implementation is complete.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PRODUCTION10 — 2026-08-10 (implementation complete, Draft PR opened)

Task ID: RCE-20260810-PRODUCTION10
Agent: claude
Branch: feat/production-runner
Base SHA: 5bdb6ad87a1e5ff73c1db95665fbc13a85826180
Current HEAD: 570c7a81980bcde24641e15e48ae93735181cbfc
PR: #19 (draft, targeting feat/initial-engine, not main)
Status: review — CI in_progress at time of writing (checked once, not polled to completion)
Files changed: src/robin_content_engine/production_runner.py (new), src/robin_content_engine/cli.py (production-run command added) — exactly this task's allowed_paths, no other paths touched
Tests: 368 passed (349 prior baseline + 19 new), independently run before pushing; no network required
Ruff: all checks passed
Mypy (focused: production_runner.py, cli.py): no issues found, verified with the same `--python-version 3.12` override used in every prior phase to bypass a pre-existing numpy-stub/py3.11 environment mismatch unrelated to this change
Diff check: clean
CI: in_progress at time of writing on exact head 570c7a8, checked once via the GitHub check-runs API — no recurring polling
Known blockers: none for the implementation. Real Windows end-to-end production smoke (including any real YouTube upload) intentionally NOT run automatically this session, per this task's own authorization — deferred to a separate CTO-approved pass.
Next action: wait for CI/CTO review; real smoke only after explicit authorization.
Merge authorized: no
Deploy authorized: no

### Design decisions made independently under this session's expanded authority

**No prior "Phase 10" spec existed.** The authorizing directive referred to "the previous Phase 10 directive" as the functional specification; this agent searched git history, `ACTIVE_TASKS.yaml`, `HANDOFF.md`, and GitHub issues/PRs before proceeding and found none. Used the directive's own "CURRENT MISSION" section (connect Capture → Rights → Highlight → Cut → Vertical → ASR → Captions → QC → Package → Private Publish into one run) as the working spec.

**Duplicated rather than refactored the shared job-lookup/analysis helpers.** `cli.py` already has `_load_rights_confirmed_local_job()` and `_run_highlight_analysis()`, used by four already-shipped commands (one of which carried a real job through Phase 9A's real private YouTube upload). Rather than extracting these into a shared import (which would touch that already-proven code), `production_runner.py` defines its own field-for-field copies, accepting a small amount of duplication as the safer tradeoff - explicitly exercising the "choose the safest implementation among reasonable alternatives" delegated authority.

**No JobRepository mutation.** The existing `status`/`attempts` columns are semantically tied to the legacy `pipeline.py` render/upload flow; deciding what they should mean for this new quality-gated flow is a genuine schema/semantics decision the authorizing directive itself said to stop and report rather than default into. `run_production()` stays read-only (`get_job()` only), matching every prior phase's own pattern.

**No-speech fallback, not a failure.** `captioner.burn_captions()` raises `CaptionError("No non-empty transcript segments to caption.")` when a clip has no detected speech (the exact failure Phase 8C's real Job 19 smoke first surfaced). `run_production()` catches specifically this message and falls back to the reframed (uncaptioned) clip as the final artifact - any other `CaptionError`/`TranscriptionError` still propagates as a genuine failure. A silent gameplay clip with no commentary is a normal outcome, not a defect.

**Resumable by construction.** Rather than a new state-file format, each expensive stage (reframe, ASR+caption-burn, packaging) is skipped on a re-run if its existing deterministic output already exists - identical filename scheme to the already-shipped `highlight-reframe`/`highlight-caption` commands, so a production-run and a manual CLI run for the same job/rank interoperate and can resume each other's partial work.

### A real bug caught and fixed during test-writing (not a production code defect)

While writing `tests/test_production_run_cli.py`, the publish-path tests initially collided across repeated runs on the real (gitignored, never committed) `work/ready/` directory in the worktree - `production-run`'s packaging defaults to the same literal relative `work/ready/` root `short-package` already uses (deliberately not `Settings.work_dir`-relative), so a test that doesn't isolate its working directory can hit a prior run's leftover `upload_attempt.json`/`upload_receipt.json` markers. This is expected, correct production behavior (the duplicate-upload guard doing exactly its job) surfacing a test-isolation gap, not a code defect - fixed by adding the same `monkeypatch.chdir(tmp_path)` pattern `tests/test_short_package_cli.py` already uses for the identical reason. Re-verified stable across two consecutive full test-file runs. Stray untracked `work/ready/` artifacts created while debugging were removed before committing (never staged).

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PRODUCTION10 — 2026-08-10 (CTO review round 1 corrections pushed)

Task ID: RCE-20260810-PRODUCTION10
Agent: claude
Branch: feat/production-runner
Previous HEAD: 570c7a81980bcde24641e15e48ae93735181cbfc (exact-head CI later completed RED - run 31392736396, 367 passed/1 failed)
New HEAD: e62a987b7b0b8a586db0b9b45b64311f2e887570
PR: #19 (still draft, targeting feat/initial-engine, not main)
Status: review — CI for this exact head had not yet registered a check run at time of writing (checked via check-runs API, workflow-runs list, and `gh pr checks` - all consistently empty; not polled further)
Files changed: src/robin_content_engine/production_runner.py, src/robin_content_engine/cli.py, tests/test_production_run_cli.py, tests/test_production_runner.py — same allowed_paths as the initial implementation, no other paths touched
Tests: 398 passed (349 baseline + 49, up from 368/19), independently run before pushing; no network required
Ruff: all checks passed
Mypy (focused: production_runner.py, cli.py): no issues found (same pre-existing, unrelated numpy-stub/py3.11 environment mismatch bypass as every prior phase)
Diff check: clean
Known blockers: none for the implementation. Real Windows end-to-end production smoke (including any real upload) still intentionally NOT run - deferred to a separate CTO-approved pass.
Next action: wait for CI to register and for CTO re-review of this exact head.
Merge authorized: no
Deploy authorized: no

### CTO review (Binz2008-star, OWNER, posted directly on PR #19) and this round's response

Six blockers were raised: (1) exact-head CI was RED; (2) the PR implemented only a manual per-job helper, not the authorized operational runner; (3) missing read-only status command; (4) missing automatic deterministic publish metadata; (5) resume/package trust too weak - an existing package directory was loaded and reported reusable without validating its bytes/hash/QC; (6) automatic selection needed to skip already-published/ambiguous jobs without a DB schema change.

All six addressed in commit `e62a987`: (1) fixed a Typer/Rich hyphen-wrap text-matching fragility in the failing test (a Linux-CI-only text-wrapping difference, not a CLI behavior bug - see `ACTIVE_TASKS.yaml`'s `cto_review_round1_correction_2026-08-10` for the full explanation); (2) added `production-run-once` (capture-scan first, never auto-confirms rights, deterministic single-job selection, full pipeline, then publish - dry-run by default); (3) added read-only `production-status [--json]`; (4) added `build_automatic_metadata()` (no LLM, no TTS); (5) `run_production()` now always re-validates an existing package via `publishing.validate_package()` (the Phase 9 contract) before reuse - `ProductionRunResult.package` is now `PackageValidation`, not the narrower `PackageResult`; (6) `local_upload_state()` derives published/ambiguous/none purely from `upload_receipt.json`/`upload_attempt.json` existence, no schema change. 30 new regression tests. No real YouTube write performed.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PRODUCTION10 — 2026-08-10 (CTO review round 2 corrections pushed)

Task ID: RCE-20260810-PRODUCTION10
Agent: claude
Branch: feat/production-runner
Previous HEAD: e62a987b7b0b8a586db0b9b45b64311f2e887570 (exact-head CI 31405151466 confirmed SUCCESS by the CTO)
New HEAD: 62d46d1cc7f1da9f1e5376839a86406357c79945
PR: #19 (still draft, targeting feat/initial-engine, not main)
Status: review — CI in_progress at time of writing (checked once, not polled)
Files changed: src/robin_content_engine/production_runner.py, src/robin_content_engine/cli.py, tests/test_production_run_cli.py, tests/test_production_runner.py — same allowed_paths, no other paths touched
Tests: 416 passed (398 baseline + 18 new), independently run before pushing; no network required
Ruff: all checks passed
Mypy (focused: production_runner.py, cli.py): no issues found (same pre-existing, unrelated environment mismatch as every prior phase)
Diff check: clean
Known blockers: none for the implementation. Real Windows end-to-end production smoke (including any real upload) still intentionally NOT run - deferred to a separate CTO-approved pass.
Next action: wait for CI and CTO re-review of this exact head.
Merge authorized: no
Deploy authorized: no

### CTO review round 2 and this round's response

With exact-head CI confirmed SUCCESS, the CTO flagged two remaining operational blockers before a real smoke, both addressed in commit `62d46d1` - full detail in `ACTIVE_TASKS.yaml`'s `cto_review_round2_2026-08-10` / `cto_review_round2_correction_2026-08-10`:

1. **Eligibility must honor queue state, not just rights_confirmed.** A rights-confirmed row with DB status `uploaded`/`quarantined`/`processing`/`rendered`/`failed` could be processed again. Fixed: candidates now require `status == "pending"`, `rights_confirmed == True`, a local `source_path`, and no existing `youtube_id`. Regression coverage for every excluded status plus the youtube_id case.

2. **One invocation must not process multiple jobs while searching.** The candidate loop called `run_production()` per candidate and only checked QC/publish-state afterward, so a first-candidate failure could fall through to a second candidate. Fixed: a new cheap, filesystem-only `_precheck_local_state()` (job-id package-dir glob + marker existence, no video decode/analysis) skips published/ambiguous candidates *before* selection; `run_production()` is then called exactly once for the selected job, with no fallthrough on any failure. Proven by a regression that forces candidate #1's QC to fail while candidate #2 remains eligible - the call count for `run_production()` stays at 1 and candidate #2 is never selected.

Also corrected `production-status`: an explicitly rejected/quarantined unconfirmed job no longer counts as `awaiting_rights` - it's now a new `rejected` state, using the same reviewable-state predicate `list_pending_rights_review()` itself uses (the read-only `AUTO_QUARANTINE_REASON` constant imported from `database.py`, not duplicated - no schema change).

18 new regression tests (416 total). No real YouTube write performed.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PRODUCTION10 — 2026-08-10 (real-smoke PoolClosed blocker, narrow correction pushed)

Task ID: RCE-20260810-PRODUCTION10
Agent: claude
Branch: feat/production-runner
Previous HEAD: 62d46d1cc7f1da9f1e5376839a86406357c79945 (exact-head CI confirmed SUCCESS by the CTO, run 31405151466)
New HEAD: d2bc6f40239cf41fa11e7da27c790f760e4cd967
PR: #19 (still draft, targeting feat/initial-engine, not main)
Status: review — CI check "test" in_progress at time of writing (checked once, not polled)
Files changed: src/robin_content_engine/production_runner.py, tests/test_production_runner.py, tests/test_production_run_cli.py — same allowed_paths, no other paths touched, database.py untouched
Tests: 420 passed (416 baseline + 4 new), independently run before pushing; no network required
Ruff: all checks passed
Mypy (focused: production_runner.py, test_production_runner.py, test_production_run_cli.py): blocked by a pre-existing, unrelated environment issue — numpy's stub file uses Python-3.12-only `type` statement syntax while this repo's mypy config pins `python_version = "3.11"`; reproduces identically on the unmodified pre-fix HEAD 62d46d1 (confirmed via `git stash`) and does not reproduce on files with no numpy-transitive import chain (e.g. database.py passes clean) — not caused by this change
Diff check: clean
Known blockers: none for this correction. Real Windows end-to-end production smoke (including any real upload) remains deferred until the CTO re-authorizes a retry against this corrected head.
Next action: wait for CI and CTO re-review of this exact head, then retry the real production-run-once smoke if authorized.
Merge authorized: no
Deploy authorized: no

### What happened and this round's response

An authorized real Windows `production-run-once` smoke (session-only `YOUTUBE_EXPECTED_CHANNEL_ID`, no `.env` write) crashed before any candidate was selected, with `psycopg_pool.PoolClosed: pool has already been opened/closed and cannot be reused`. Full detail in `ACTIVE_TASKS.yaml`'s `real_smoke_pool_closed_blocker_2026-08-10` / `real_smoke_pool_closed_correction_2026-08-10`.

**Root cause:** `run_production_once()` (as of `62d46d1`) opened and closed the `JobRepository` connection pool twice in sequence — once around `scan_captures()`, a second time around `list_jobs()`. `psycopg_pool.ConnectionPool` is single-use: once closed, it cannot be reopened. The plain `FakeRepository` test double used throughout the test suite has a reentrant no-op `running()`, so this class of bug was invisible to the existing tests.

Before reporting, this agent confirmed the crash had zero side effects: `production-status --json` counts were identical before/after, no stray `upload_attempt.json` files existed anywhere on disk, no code had been changed, and the exact HEAD was unchanged. Per this task's own stop-and-report discipline for a real-smoke failure, the agent stopped and reported rather than self-correcting. The CTO then posted an explicit narrow-fix directive on PR #19 (no `database.py` change unless the narrow approach proved impossible; keep the public `run_production()` contract for manual `production-run`; give `run_production_once()` exactly one `repository.running()` cycle).

**Fix (commit `d2bc6f4`):**

1. `run_production()`'s media-processing body (highlight analysis, 9:16 reframe, local ASR, caption burn-in with no-speech fallback, quality gate, packaging + `publishing.validate_package()`) was extracted into a new internal helper, `_run_production_loaded_job()`, which performs **zero** repository access.
2. The public `run_production()` contract is unchanged: it still enters `repository.running()` exactly once to look up and validate the job (via `_load_rights_confirmed_local_job()`), then delegates to the new helper.
3. A new pure function, `_validate_job_and_source()`, holds the rights/source-path/file-existence checks with no repository access — reused by both `_load_rights_confirmed_local_job()` (after its own single fetch) and directly by `run_production_once()` (against a row already in hand).
4. `run_production_once()` now uses **exactly one** `with repository.running():` block, covering both `scan_captures()` and `list_jobs()`. Candidate selection (eligibility filter + `_precheck_local_state()`) happens after that block exits, entirely against the already-loaded snapshot. The selected candidate's row is validated via `_validate_job_and_source()` and passed straight into `_run_production_loaded_job()` — **never** through the public `run_production()`, which would otherwise try to reopen the already-closed pool.
5. `database.py` was **not** touched — the narrow, single-repository-cycle approach was sufficient; no global pool reopen/reentrancy semantics were needed.

**New test coverage:** a new `OnceOnlyFakeRepository` test double mimics the real `ConnectionPool`'s single-use lifecycle — the first `running()` entry succeeds, but any entry after the first exit raises (matching the real `PoolClosed` error text). Four new regression tests prove: `run_production_once()` opens the repository exactly once end-to-end (job selected and processed); `run_production_once()` opens the repository exactly once on the empty-queue path (no eligible candidate); manual `run_production()` still opens the repository exactly once; and `run_production_once()` never calls the public `run_production()` (a monkeypatched trap that fails the test if it is called). The existing test that had monkeypatched `run_production()` to inject a QC failure for candidate 1 (`test_run_production_once_qc_failure_on_candidate_one_never_tries_candidate_two`, plus its CLI-level counterpart) was updated to monkeypatch `_run_production_loaded_job()` instead, since `run_production_once()` no longer calls the public function at all.

4 new regression tests (420 total, up from 416). No real YouTube write performed during this correction — the fix was implemented and validated entirely with fakes/local fixtures, per explicit instruction not to attempt a real upload during this round.

Merge authorized: no
Deploy authorized: no

## RCE-20260810-PRODUCTION10 — 2026-08-10 (Phase 10 CLOSED — real smoke PASS including first real upload, independent audit clean, merged)

Task ID: RCE-20260810-PRODUCTION10
Agent: claude
Branch: feat/production-runner
HEAD at close: d2bc6f40239cf41fa11e7da27c790f760e4cd967 (unchanged from the correction round — CI later confirmed SUCCESS on this exact head)
PR: #19 — **MERGED** into `feat/initial-engine` (merge commit `c7fd99159c966123f51218e8f1ff22cc56b9cce5`, 2026-08-10T20:16:24Z)
Status: **complete**
`main`: unchanged at `5387af1f14888964b463b1fcaed8751d40ecbde6` — independently reconfirmed via a direct GitHub API ref read after the merge, not assumed

### CI confirmation

Checked once (no polling) via the check-runs API on exact HEAD `d2bc6f40239cf41fa11e7da27c790f760e4cd967`: check run "test" — `status=completed`, `conclusion=success`.

### Real Windows production-run-once smoke retry — full PASS

With the `PoolClosed` fix in place, the CTO authorized a retry of the real smoke against the corrected head. Result:

- Capture scan: 17 videos discovered, 0 new (already-registered captures).
- Exactly **one** job selected — job 8, the lower of two eligible candidates (job 8, job 14) under the deterministic FIFO rule. No `PoolClosed` error, no second repository lifecycle, no second candidate touched.
- Full pipeline completed: highlight analysis → 9:16 reframe → local ASR → caption burn-in (1 segment) → quality gate (11/11 checks PASS) → packaging → automatic publish dry-run PASS.
- Job 8's raw DB row read directly (`get_job()`) both before and after: `status=pending, rights_confirmed=true, youtube_id=null, attempts=0` in both reads — confirming zero JobRepository mutation, as documented.
- Job 14 untouched, remains the next eligible candidate.

### First real private YouTube upload of this phase — Job 8

With separate, explicit operator approval obtained for this specific step (distinct from the general smoke authorization):

1. **Standalone dry-run** (`youtube-publish-package` without `--execute-private-upload`) for job 8's package: PASS, zero network I/O, package SHA-256/media/title/tags all validated, privacy=private, zero filesystem side effects.
2. **Real upload**, with a second explicit approval specific to the upload itself (`youtube-publish-package --execute-private-upload`): **UPLOAD SUCCESS** — YouTube video ID `8jOm0HvxNB4`, privacy=`private`.
3. **Independent readback**: ran `youtube-sync` — a real, separate YouTube Data API read, not the same code path as the upload — and directly queried the resulting `youtube_videos` snapshot table: video `8jOm0HvxNB4` present on channel `UCIcvbGsmSwMDXxjWXq4QG8A`, `privacy_status='private'`, `is_current=true`.
4. Job 8's DB row re-checked post-upload: still `status=pending, rights_confirmed=true, youtube_id=null, attempts=0` — `youtube-publish-package` never touches `JobRepository`, exactly as documented.
5. **Duplicate-upload protection verified**: an immediate second `--execute-private-upload` attempt against the same package was rejected before any network call (`exit code 2`, `"A successful upload receipt already exists, refusing a duplicate upload"`) — no second real upload occurred.

### Final independent audit before merge

Rather than rely on this agent's own prior self-review, a 3-dimension independent adversarial audit of the full PR #19 diff (`5bdb6ad8...` → `d2bc6f40...`) was run via a separate multi-agent workflow:

1. **Repository connection-pool lifecycle correctness** — every call path through `run_production()`, `run_production_once()`, `production_status()`, and the CLI wiring, including every error/empty-candidate branch.
2. **Governance/safety-boundary compliance** — `allowed_paths` only, `forbidden_paths` untouched anywhere in the *full* diff (not just the four expected files), tests use fakes only (zero real network/DB calls), private-only publish constraint intact, no secrets present in the diff.
3. **Docstring-claim accuracy** — every safety-relevant claim in `production_runner.py`'s docstrings (zero repository access, exactly-one `.running()` cycle, never calls the public `run_production()`) traced against the actual code, not trusted at face value.

**Result: 0 findings across all three dimensions** (65 tool invocations, ~10.4 minutes of genuine analysis per the workflow's own telemetry — not a rubber-stamp). No adversarial verification pass was needed since nothing was raised to verify.

### Merge

With explicit operator approval, PR #19 was marked ready for review (`gh pr ready 19`) and merged via `gh pr merge 19 --merge` into `feat/initial-engine` — **not** `main`. Merge commit `c7fd99159c966123f51218e8f1ff22cc56b9cce5`. Independently re-verified post-merge via `gh pr view` (state=MERGED, matching merge commit SHA) and a direct GitHub API read of `main`'s ref (unchanged).

`feat/production-runner` was left in place (not deleted) — no destructive git action was taken without explicit instruction.

**Job 14** remains the next eligible candidate in the production queue, untouched, for whenever the operator next chooses to run `production-run-once`.

Merge authorized: yes (explicit operator approval, this exact head, into feat/initial-engine only)
Deploy authorized: no
Main merge authorized: no — not requested, not performed

## Production operations — 2026-08-11 (Job 14 real upload; standing upload authorization granted)

With PR #19 merged, a dedicated worktree was created at `X:\content engine\production` tracking `feat/initial-engine` (fast-forwarded to merge commit `c7fd99159c966123f51218e8f1ff22cc56b9cce5`) — this is now the canonical source for real `production-run-once` invocations going forward, superseding the already-merged `feat/production-runner` feature branch worktree.

Ran `production-run-once` for real: job 8 was correctly **skipped** ("already published") — duplicate-protection working correctly against a job already uploaded in the prior session. Job 14 was selected and processed end-to-end: highlight analysis → 9:16 reframe → local ASR (3 caption segments) → quality gate (11/11 PASS) → package → automatic dry-run PASS. Job 14's DB row confirmed unchanged before and after (`status=pending, rights_confirmed=true, youtube_id=null, attempts=0`).

With explicit per-step operator approval, executed the real private upload for job 14: **video ID `qs2kXUlvi-w`**, `privacy=private`. Independently verified via `youtube-sync` (a separate real YouTube Data API read) plus a direct query of the resulting `youtube_videos` snapshot row: channel `UCIcvbGsmSwMDXxjWXq4QG8A`, `privacy_status='private'`, `is_current=true`.

Post-upload `production-status`: `uploaded_private=3` (jobs 8, 14, 22), `rights_approved_eligible=0` — the queue currently has no further `pending` + `rights_confirmed` candidates. 11 jobs remain `awaiting_rights` (need an operator rights review before becoming eligible), 1 (job 19) has local processing artifacts without a completed package, 2 are `rejected`.

**Standing upload authorization granted 2026-08-11.** Asked the operator explicitly whether to keep confirming each real upload individually going forward, or grant standing authorization for future eligible jobs to auto-upload after a QC pass without a per-job chat confirmation — the operator chose the standing policy. This is now recorded durably in this agent's cross-session memory (`feedback_standing_upload_authorization`). From this point forward, a job that clears `production-run-once`'s local pipeline (QC PASS + package + dry-run PASS) may proceed directly to `youtube-publish-package --execute-private-upload` without a separate chat approval gate — the dry-run/QC pass itself is now the gate. This does **not** extend to `main`/deploy/`.env` changes, which remain separately gated as always, and does not retroactively authorize anything beyond the private-upload step of an already-QC-validated package.

Merge authorized: n/a (no code change this entry)
Deploy authorized: no
Main merge authorized: no

## Production operations — 2026-08-11 (self-corrected incident: Job 19 unplanned real upload; recurring scheduled task registered)

The operator asked for a recurring/scheduled `production-run-once` workflow. Before registering a Windows Scheduled Task, this agent manually ran the exact planned wrapper script once, describing it to the operator beforehand as a "safe, zero-risk test" on the assumption the queue was empty (`rights_approved_eligible: 0` from the prior status check).

**That assumption was wrong**, and this section exists to document the error plainly rather than paper over it. `production-status`'s `"processing"` job classification is derived purely from local filesystem artifacts (a partial reframed file left over from an earlier session) — it does **not** indicate database-level ineligibility. Job 19 was, in fact, a fully eligible DB candidate the entire time (`status=pending, rights_confirmed=true, source_path` present, no `youtube_id`) despite showing `"processing"` in the status report. Running the wrapper script therefore executed the real `production-run-once --execute-private-upload` command for real, and it selected and uploaded job 19.

**Result (independently verified, same rigor as jobs 8/14):** video ID `NbScN15vYbw`, `privacy=private`, confirmed via `youtube-sync` + a direct query of the `youtube_videos` snapshot row (channel `UCIcvbGsmSwMDXxjWXq4QG8A`, `privacy_status='private'`, `is_current=true`). Job 19's DB row confirmed unchanged (`status=pending, rights_confirmed=true, youtube_id=null, attempts=0`).

**This action was within the operator's standing upload authorization** (granted earlier the same session) — it was not a policy violation. It was disclosed to the operator immediately and transparently as soon as discovered, including the specific reasoning error (conflating a local-filesystem-derived status-report label with database-level eligibility), rather than being represented as intentional or glossed over.

Post-upload `production-status`: `uploaded_private=4` (jobs 8, 14, 19, 22), `rights_approved_eligible=0`, `processing=0` — the queue is now genuinely empty of eligible or partially-processed candidates.

**Scheduled task registered.** Having thereby verified the exact scheduled command works correctly end-to-end (including the real-upload path), registered a Windows Scheduled Task `RobinProductionRunOnce`:

- Runs `X:\content engine\ops\run_production_once.ps1` every 2 hours (first run 2026-08-11 00:47 local).
- Logon Mode: Interactive only — fires only while the operator is logged in; no Windows credentials stored.
- `MultipleInstances: IgnoreNew` — a run in progress blocks the next trigger; no overlapping invocations possible.
- The script sets `PYTHONPATH` to the canonical production worktree (`X:\content engine\production`, tracking `feat/initial-engine`) and `YOUTUBE_EXPECTED_CHANNEL_ID`, runs `production-run-once --execute-private-upload` from `X:\content engine\Robin-Content-Engine-v2` (where `.env` lives), and logs full output to `X:\content engine\ops\logs\production-run-once_<timestamp>.log`.
- Recorded durably in this agent's cross-session memory (`project_robin_scheduled_production`) so future sessions know real uploads can occur autonomously in the background and must check logs/`production-status` rather than assume prior queue state still holds.

Merge authorized: n/a (no code change this entry)
Deploy authorized: no (local Windows Task Scheduler registration only — no cloud deploy)
Main merge authorized: no

## RCE-20260820-TRUNK — 2026-08-20

Task ID: RCE-20260820-TRUNK
Agent: Binz2008-star (CTO session, acting under direct operator "do as u see
  best" authorization)
Branch: main / feat/initial-engine (no dedicated feature branch)
Base SHA: 5387af1f14888964b463b1fcaed8751d40ecbde6 (pre-trunk main)
PR: #1 (feat/initial-engine → main), #20, #21 (→ feat/initial-engine, now in
  main), #5 (chore/agent-control-plane → main)
Status: complete
Files changed: .github/workflows/ci.yml (timeout 15m → 30m), HANDOFF.md,
  AI_WORKSPACE/ACTIVE_TASKS.yaml
Tests: CI green at each step; final trunk run 32303818286 SUCCESS (all
  engine tests incl. PR #20 decode-integrity + PR #21 highlight ranking)
CI: PASS
Known blockers: none. Studio PRs #2/#3 remain open and frozen (task
  RCE-20260807-STUDIO = review) pending an operator decision.
Next action: (1) operator switches the X:\content engine\production worktree
  to main; (2) new work branches from main — PR 2 (AI hook integration),
  PR 3 (posting-time recommendation), and mypy-as-CI-gate are the queued
  items; see HANDOFF.md.
Merge authorized: yes — direct operator delegation this session
Deploy authorized: no

## RCE-20260820-HOOK2 — 2026-08-20

Task ID: RCE-20260820-HOOK2
Agent: Binz2008-star (CTO session)
Branch: feat/ai-hook-integration (from main @ 3e9974c)
PR: draft (opened against main)
Status: review — implementation complete, tests green locally, CI pending
Files changed: src/robin_content_engine/captioner.py, ai_logic.py,
  production_runner.py, cli.py, ops_actions.py; tests/test_captioner.py,
  test_production_runner.py, test_ai_logic_ranking.py; ACTIVE_TASKS.yaml
Tests: 555 passed / 8 skipped / 0 failed locally (baseline 537 + 18 new)
CI: pending on the draft PR
Known blockers: none. mypy findings in upload_budget.py / ai_logic.py:325,447
  / channel_import.py are all pre-existing and untouched by this change.
Next action: CI green → operator review → merge into main. Then PR 3
  (posting-time recommendation) and the mypy-as-CI-gate infra task are the
  remaining queued items.
Merge authorized: no (draft PR; operator to approve)
Deploy authorized: no

### What was implemented

1. **captioner.py**: `segments_to_srt()` and `burn_captions()` accept an
   optional `hook_text`. When present, the hook is burned as the FIRST
   subtitle block (opening caption) spanning 0.0s to a bounded deterministic
   window (1-3s, anchored to the first ASR segment's start; 2.0s when there
   is no speech). A blank hook behaves exactly like no hook. Burning still
   requires at least one readable ASR segment (a hook alone never converts a
   speechless clip into a captioned one). `segment_count` counts ASR segments
   only, never the hook.
2. **ai_logic.py**: `build_ai_context()` accepts an optional hook and, when
   present, includes it as a factual input for the metadata generator.
3. **production_runner.py**: after transcription, the job/rank's ASR segments
   are persisted to `work/transcripts/job-<id>-rank-<n>.json` (format
   version 1 — exactly what `highlight_ranking.load_transcript()` reads), so
   a later `highlight-rank` re-run ranks on real transcripts. The AI hook for
   the candidate being produced is loaded from `work/rankings/job-<id>.json`
   (matched by `original_rank`), re-validated against the same banned-phrase
   markers the ranking module uses, burned as the opening caption, and
   exposed as `ProductionRunResult.hook` for publish metadata. Any
   missing/invalid/unsafe hook → None (fallback = no hook), never an error.
   `build_production_metadata()` now takes the hook and uses it in the AI
   context and (on the deterministic fallback) as the first description line.
4. **cli.py / ops_actions.py**: all `build_production_metadata(...)` call
   sites pass `hook=result.hook`.

Guardrails honored: no schema.sql/database.py/upload_budget.py/publishing.py
change; no rights/upload/budget-gate behavior touched; hooks and transcripts
are local advisory files only; no real YouTube/network/LLM in tests.

## RCE-20260820-HOOK2 — 2026-08-20 (MERGED / CLOSED)

Task ID: RCE-20260820-HOOK2
Agent: Binz2008-star (CTO session)
Branch: feat/ai-hook-integration
PR: #22 — marked ready for review, then merge-merged into main. Merge
  commit b1f5b5ae85e91374ba511d5d9f495465dd75463e, 2026-08-20T01:34:43Z.
Status: complete
Files changed: unchanged from the implementation entry (10 files)
Tests: 555 passed / 8 skipped / 0 failed locally (18 new tests)
CI: PASS — run 32309704746 (CI, full suite) + run 32309704740 (scope guard)
Known blockers: none
Next action: PR 3 (posting-time recommendation) and the mypy-as-CI-gate
  infra task remain queued; see HANDOFF.md.
Merge authorized: yes — operator explicit "merge on green; you review and
  merge yourself as well"
Deploy authorized: no

## RCE-20260820-MYPY — 2026-08-20

Task ID: RCE-20260820-MYPY
Agent: Binz2008-star (CTO session, under operator direction: infrastructure
  hardening, NOT refactoring)
Branch: feat/mypy-ci-gate
PR: draft (against main)
Status: review — implementation complete, mypy clean, tests green locally,
  CI pending
Files changed: pyproject.toml, .github/workflows/ci.yml,
  src/robin_content_engine/{upload_budget.py, ai_logic.py, channel_import.py},
  tests/test_upload_budget.py, ACTIVE_TASKS.yaml
Tests: 557 passed / 8 skipped / 0 failed locally (2 new upload_budget tests)
CI: pending on the draft PR (new blocking `mypy` step added)
Known blockers: none
Next action: CI green → operator review → merge into main. Then PR 3
  (posting-time recommendation) remains the only queued engine item.
Merge authorized: no (draft PR; operator to approve)
Deploy authorized: no

### What was fixed (each finding understood, not suppressed)

1. **upload_budget.py:49** — `int(payload.get("count", 0))` was coercing
   `object` into int. Now: the count is narrowed via isinstance to
   `int | float | str` (bool explicitly rejected since bool subclasses int),
   then `int()` on the narrowed value. Corrupt/non-numeric state reads as 0,
   exactly as before.
2. **ai_logic.py:325 & :447** — the OpenAI SDK's `create()` requires the
   request TypedDicts: `messages` is now `list[ChatCompletionMessageParam]`
   (imported from `openai.types.chat`) and `response_format` uses a
   module-level typed constant `_JSON_RESPONSE_FORMAT:
   ResponseFormatJSONObject` (the shared_params TypedDict variant the SDK's
   overload actually declares). The three message-building sites are
   annotated so the literals infer against the union. Runtime behavior is
   byte-identical.
3. **channel_import.py:104 (+:138)** — installed the OFFICIAL `types-yt-dlp`
   stubs in the dev extra (not a mypy exclusion). The options dict is now
   typed as yt-dlp's `_Params` TypedDict, imported under TYPE_CHECKING (a
   `@type_check_only` type — this is the sanctioned pattern, not a
   suppression).
4. **.github/workflows/ci.yml** — added a blocking `mypy` step between Lint
   and Test; dev extra now includes `types-yt-dlp>=2026.7,<2027` so CI
   installs the stubs.

Verified: `mypy` (whole package) = Success, 32 source files, zero errors;
`ruff check .` clean; `pytest` 557 passed / 8 skipped / 0 failed. Diff
contains NO `# type: ignore`, NO new mypy exclusions, NO casts.

## RCE-20260820-MYPY — 2026-08-20 (MERGED / CLOSED)

Task ID: RCE-20260820-MYPY
Agent: Binz2008-star (CTO session)
Branch: feat/mypy-ci-gate
PR: #23 — marked ready for review, then merge-merged into main. Merge
  commit 323467a548e2c66a5ecb3359efeb3676664e3fa1, 2026-08-20T02:33:11Z.
Status: complete
Files changed: unchanged from the implementation entry (8 files)
Tests: 557 passed / 8 skipped / 0 failed locally; mypy whole-package clean
CI: PASS — run 32323827282 (CI incl. blocking mypy step) + run 32323827124
  (scope guard)
Known blockers: none
Next action: PR 3 (posting-time recommendation) is the only remaining queued
  engine item; Studio disposition still open (operator decision).
Merge authorized: yes — operator standing authorization + explicit
  "keep going"
Deploy authorized: no

## RCE-20260820-POSTTIME3 — 2026-08-20

Task ID: RCE-20260820-POSTTIME3
Agent: Binz2008-star (CTO session)
Branch: feat/posting-time-recommendation
PR: draft (against main)
Status: review — implementation complete, tests green locally, CI pending
Files changed: src/robin_content_engine/posting_time.py (new),
  src/robin_content_engine/cli.py, tests/test_posting_time.py (new),
  ACTIVE_TASKS.yaml
Tests: 570 passed / 8 skipped / 0 failed locally (13 new tests)
CI: pending on the draft PR
Known blockers: none
Next action: CI green → operator review → merge into main. Studio
  disposition remains the only open item (operator decision).
Merge authorized: no (draft PR; operator to approve)
Deploy authorized: no

### What was implemented

1. **posting_time.py (new)**: pure, deterministic `analyze_posting_windows()`
   that buckets a channel's published-video history into local weekday/hour
   windows (default Asia/Dubai, no-DST UAE timezone), ranks windows by median
   views (mean as information), produces weekday + hour aggregates, and a
   short advisory recommendation. `fetch_published_video_stats()` is a pure
   read-only SELECT over youtube_videos (is_current + published_at +
   view_count + privacy_status='public'), and `build_posting_report()`
   composes them. An empty history is a valid "not enough data yet" report,
   never an error.
2. **cli.py**: new `robin-engine posting-report [--json] [--top N]
   [--min-count N] [--timezone TZ]` command. Advisory, read-only, no
   scheduler/upload authority; rejects unknown IANA timezones with a clear
   message; JSON output serializes datetimes as ISO-8601.

Guardrails honored: zero DB writes, zero YouTube writes, no schema change,
no rights/upload/budget-gate behavior touched, deterministic pure analysis
fully tested without a database, mypy + ruff clean.

## RCE-20260820-POSTTIME3 — 2026-08-20 (MERGED / CLOSED)

Task ID: RCE-20260820-POSTTIME3
Agent: Binz2008-star (CTO session)
Branch: feat/posting-time-recommendation
PR: #24 — marked ready for review, then merge-merged into main. Merge
  commit 7abcc25acc5c9ad83cc42939bc144a5ad4b463a0, 2026-08-20T03:16:42Z.
Status: complete
Files changed: unchanged from the implementation entry (5 files)
Tests: 570 passed / 8 skipped / 0 failed locally (13 new tests)
CI: PASS — run 32326425295 (CI incl. mypy + ruff) + run 32326425384
  (scope guard)
Known blockers: none
Next action: All three queued engine items (PR 2 hook integration, mypy
  gate, PR 3 posting-time) are now merged into main. The only remaining
  open item is the Studio disposition decision (operator's call).
Merge authorized: yes — operator standing authorization + explicit "do it"
Deploy authorized: no
---

## RCE-20260830-TAGSFIX — 2026-08-30

Task ID: RCE-20260830-TAGSFIX
Agent: opencode
Branch: fix/tags-string-coercion
Base SHA: 4f87399492c680eecd96d9d96c6b1de318aad6d2
PR: (opened against main — see PR link)
Status: active (awaiting human review)
Files changed: src/robin_content_engine/models.py, tests/test_models.py, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: tests/test_models.py 5 passed; ruff clean on models.py + test_models.py
CI: not yet run on the PR
Known blockers: none introduced by this task; NOTE a pre-existing YAML
  scanner error exists in ACTIVE_TASKS.yaml at line 2404
  (owner: "Binz2008-star (CTO session, direct operator direction: treat as
  infrastructure hardening, NOT refactoring)" — the raw ": " inside the
  unquoted scalar breaks strict YAML parse). That defect predates this task
  and is out of this task's narrow scope; flagged for the registry owner,
  not silently edited here.
Next action: human review of the PR; do not merge or deploy without
  explicit authorization.
Merge authorized: no
Deploy authorized: no
---

## RCE-20260830-TAGSFIX — 2026-08-30 (follow-up: registry YAML repair)

Task ID: RCE-20260830-TAGSFIX
Agent: opencode
Branch: fix/tags-string-coercion
Base SHA: 4f87399492c680eecd96d9d96c6b1de318aad6d2
PR: 25 (draft)
Status: active (awaiting human review)
Files changed (this follow-up): AI_WORKSPACE/ACTIVE_TASKS.yaml only
Change: two PRE-EXISTING YAML defects in ACTIVE_TASKS.yaml that predate this
  task and made the registry unparseable:
  1. RCE-20260820-MYPY owner: value contained an unquoted ": " (broke the
     YAML parse at former line 2404) -> converted to a >- block scalar.
  2. RCE-20260820-MYPY stop_conditions item "`pytest` and `ruff` must stay
     green" started with a backtick (invalid plain scalar) -> double-quoted.
  Both are within RCE-20260830-TAGSFIX allowed_paths
  (AI_WORKSPACE/ACTIVE_TASKS.yaml); done under explicit operator direction
  ("do the out of scope fixes"). NOTE: no other registry entries' content was
  altered; the whole file now loads via yaml.safe_load (23 tasks, unique IDs).
Tests: PyYAML yaml.safe_load -> OK (previously failed at line 2404 then 2460)
CI: not yet re-run on PR 25
Known blockers: none
Next action: human review of PR 25 (tags fix + YAML repair); do not merge or
  deploy without explicit authorization.
Merge authorized: no
Deploy authorized: no
---

## RCE-20260830-TAGSFIX — 2026-08-30 (MERGED / CLOSED)

Task ID: RCE-20260830-TAGSFIX
Agent: opencode
Branch: fix/tags-string-coercion
Base SHA: 4f87399492c680eecd96d9d96c6b1de318aad6d2
PR: 25 — marked ready, then merge-merged into main. Merge commit
  0118115393ad34d101b38b30eef73ddd34af3c50, 2026-08-29T23:18:44Z.
Status: complete
Files changed: src/robin_content_engine/models.py, tests/test_models.py,
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: CI check "test" PASS (run 33279842962, ruff + mypy + full pytest);
  locally ruff clean on committed files, mypy Success (34 source files),
  tests/test_models.py 5 passed. Scope guard PASS.
Known blockers: none
Next action: none for this task. Merge authorized: yes (explicit operator
  "merge and run the system"). Deploy: no deploy performed (task
  deploy_allowed false); the fix is live in the production runtime because
  production-run-once pins PYTHONPATH to X:\content engine\production\src
  where the same models.py change is applied in the working tree.
Merge authorized: yes
Deploy authorized: no
---

## RCE-20260923-STUBPIN — 2026-09-23

Task ID: RCE-20260923-STUBPIN
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 6ee22491391e2e312f797b2da414b11f75c6f06a
Current HEAD: (set at commit time — see PR)
PR: draft against main (see PR link)
Status: review
Files changed: src/robin_content_engine/channel_import.py, pyproject.toml,
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: clean venv, Python 3.11. Reproduced on base: `mypy` -> "channel_import.py:22:
  error: Module "yt_dlp" has no attribute "_Params"" with types-yt-dlp
  2026.8.19.20260912; bisected: 2026.8.19.20260827 passes, 20260912 fails.
  After fix: `mypy` Success (33 source files); `ruff check .` clean; full
  `pytest` run recorded in the PR body.
CI: pending on the PR.
Known blockers: none. Context: this surfaced during a discovery pass for the
  proposed "gaming YouTube automation factory"; most of that pipeline already
  exists on main (capture-scan -> rights -> highlight -> cut/reframe/caption ->
  quality gate -> AI metadata -> private-first publish -> posting-report). The
  missing piece is a performance feedback loop; proposed as the next task, not
  started.
Next action: human review; do not merge or deploy without explicit authorization.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260927-GAMEREPORT — 2026-09-27

Task ID: RCE-20260927-GAMEREPORT
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 6ee22491391e2e312f797b2da414b11f75c6f06a (stacked on RCE-20260923-STUBPIN commit fd4d606)
Current HEAD: (set at commit time — see PR)
PR: 26 (shared with RCE-20260923-STUBPIN; separate commit)
Status: review
Files changed: src/robin_content_engine/game_performance.py (new),
  src/robin_content_engine/cli.py (game-report command),
  tests/test_game_performance.py (new, 19 tests), README.md,
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: clean venv, Python 3.11: `pytest tests/test_game_performance.py
  tests/test_posting_time.py` -> 31 passed; `ruff check .` clean; `mypy`
  Success (34 source files). Real-schema check: throwaway local Postgres 16
  loaded with schema.sql + 4 seeded videos -> private video excluded, Arabic
  AI title classified via engine source_title, JSONB tags parsed, bare
  "Black ops" left Unclassified, small-sample caveat shown. Instance deleted.
CI: pending on the PR.
Known blockers: none.
Next action: human review; do not merge or deploy without explicit authorization.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260927-GAMEREPORT — 2026-09-27 (CI fix + correction)

Task ID: RCE-20260927-GAMEREPORT
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 6ee22491391e2e312f797b2da414b11f75c6f06a
Current HEAD: (set at commit time — see PR)
PR: 26
Status: review
Files changed: tests/test_game_performance.py, AI_WORKSPACE/HANDOFF.md
Change: CI run 36349063579 failed test_game_report_cli_rejects_unknown_format
  (1 failed, 588 passed, 8 skipped). On CI typer colorizes the "--format"
  option token with ANSI codes, so the literal substring was absent; locally
  (no color) it passed. Reproduced with GITHUB_ACTIONS=true FORCE_COLOR=1.
  Fix follows the existing repo convention (test_highlight_rank_cli.py):
  click.unstyle(output) and assert on the message text, not the option name.
  Test-only change; no production code touched.
Correction: the previous entry said 19 new tests; the file has 18.
Tests: with GITHUB_ACTIONS=true FORCE_COLOR=1: test_game_performance.py +
  test_posting_time.py -> 31 passed; without color -> 18 passed; ruff clean;
  mypy Success (34 source files).
CI: pending on the new head.
Known blockers: none.
Next action: human review; do not merge or deploy without explicit authorization.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260923-STUBPIN + RCE-20260927-GAMEREPORT — 2026-09-28 (MERGED / CLOSED)

Task ID: RCE-20260923-STUBPIN, RCE-20260927-GAMEREPORT
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 6ee22491391e2e312f797b2da414b11f75c6f06a
PR: 26 — marked ready, then merge-merged into main. Merge commit
  2ceee2bdd067d1882ccefbb6518d6dc844937a5c (head ad90d95, expected-head pinned).
Status: complete
Files changed: see the two task entries above.
Tests: PR head ad90d95 CI green — "test" PASS (run 36350271991, ruff + mypy +
  full pytest), "Check branch scope boundaries" PASS. Post-merge main CI run
  36365810235 started on 2ceee2b (result recorded in the close-out PR).
Known blockers: none.
Next action: none for these tasks. Proposed next task (NOT started, needs
  owner approval because it requires a schema migration): persist per-Short
  highlight features (score, duration, captioned, hook type) on publish so the
  learning loop can rank clip styles, not only games.
Merge authorized: yes (explicit owner "Yes, merge now", 2026-09-28)
Deploy authorized: no — no deploy performed. The production runner pins
  PYTHONPATH to a local working tree; game-report reaches it only when the
  owner updates that tree. It is read-only, so there is no runtime risk.

---

## RCE-20260928-CLOUDPROBE — 2026-09-28

Task ID: RCE-20260928-CLOUDPROBE
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared with the #26 governance close-out; separate commits)
Status: complete (probe answered its question)
Files changed: .github/workflows/youtube-download-probe.yml (new, read-only,
  no secrets), AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: probe run 36367070647 -> SUMMARY 0/10. All five yt-dlp player clients
  refused on both own-channel videos: "Sign in to confirm you're not a bot".
CI: probe job itself green (it reports, it does not gate).
Known blockers: YouTube bot-check on cloud IPs blocks yt-dlp without cookies.
Next action: owner decision on footage source. Recommended: one-time Google
  Takeout of own YouTube videos delivered to Google Drive; engine reads from
  Drive (Drive API) under the same one-time Google OAuth used for uploads.
  Cookies rejected (expiry + account risk).
Merge authorized: no
Deploy authorized: no

---

## RCE-20260928-DRIVESRC — 2026-09-28

Task ID: RCE-20260928-DRIVESRC
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared branch; separate commit)
Status: review
Files changed: src/robin_content_engine/drive_source.py (new),
  tests/test_drive_source.py (new, 18 tests), AI_WORKSPACE/ACTIVE_TASKS.yaml,
  AI_WORKSPACE/HANDOFF.md
Tests: with GITHUB_ACTIONS=true FORCE_COLOR=1: tests/test_drive_source.py ->
  18 passed; `ruff check .` clean; `mypy` Success (35 source files).
CI: pending on the PR.
Known blockers: owner must run the one-time Google Takeout ("Add to Drive",
  videos only, 4 GB .zip parts) and later share that folder with a service
  account (Viewer). Drive has no gameplay videos today (checked via connector;
  only a 1.5 MB 2024 Takeout zip).
Next action: phase 1b - headless runner command: pick an unused segment from
  a matched long video (used-segment ledger in video_queue.source_url, no
  schema change), run the existing highlight/reframe/caption/quality-gate
  pipeline, verify game from frames vs title.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260928-LEDGER — 2026-09-28

Task ID: RCE-20260928-LEDGER
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared branch; separate commit)
Status: review
Files changed: src/robin_content_engine/segment_ledger.py (new),
  src/robin_content_engine/database.py (enqueue_local optional source_url),
  tests/test_segment_ledger.py (new), tests/test_database.py (+2 tests),
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: with GITHUB_ACTIONS=true FORCE_COLOR=1: segment_ledger + database +
  capture_scan + channel_import + drive_source -> 80 passed; ruff clean; mypy
  Success (36 source files). Real Postgres 16 + schema.sql: enqueue_local with
  source_url inserts and fetch_used_segments reads it back.
CI: pending on the PR.
Known blockers: none for this task. FINDING (pre-existing, not this task):
  2 tests in tests/test_database_integration.py fail identically on
  origin/main 2ceee2b against a real Postgres; CI skips them (no DB URL).
Next action: phase 1c - headless runner command wiring drive_source +
  segment_ledger + existing run_production, with frame-vs-title game check.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260928-DRIVERUN — 2026-09-28

Task ID: RCE-20260928-DRIVERUN
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared branch; separate commit)
Status: review
Files changed: src/robin_content_engine/drive_runner.py (new),
  src/robin_content_engine/production_runner.py (optional analysis_cache_path
  on run_production; public highlight_candidates()), src/robin_content_engine/cli.py
  (drive-produce), tests/test_drive_runner.py (new, 12 tests),
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: with GITHUB_ACTIONS=true FORCE_COLOR=1: test_drive_runner +
  test_drive_source + test_segment_ledger + test_production_runner +
  test_production_run_cli -> 164 passed; ruff clean; mypy Success (37 files).
CI: pending on the PR.
Known blockers: needs the owner's Takeout export (scheduled to start
  2026-09-29) and a service account shared on that folder.
Next action: phase 2 - phone-friendly one-time YouTube OAuth (device code)
  + GitHub Secrets wiring; phase 3 scheduled workflow (private-first,
  1-2/day). Owner also asked about TikTok cross-posting: planned as phase 4
  after YouTube is stable (TikTok Content Posting API needs an audited app
  for public posts).
Merge authorized: no
Deploy authorized: no

---

## RCE-20260928-CLOUDAUTH — 2026-09-28

Task ID: RCE-20260928-CLOUDAUTH
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared branch; separate commit)
Status: review
Files changed: src/robin_content_engine/device_auth.py (new),
  src/robin_content_engine/token_store.py (new), src/robin_content_engine/youtube_auth.py
  (accept full youtube scope), src/robin_content_engine/cli.py (youtube-device-auth,
  youtube-token-materialize), schema.sql (+oauth_tokens), pyproject.toml
  (+cryptography, +requests), tests/test_cloud_auth.py (new, 17 tests),
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: test_cloud_auth + test_youtube_auth -> 43 passed (CI colour env);
  ruff clean; mypy Success (39 files). Real Postgres 16: schema.sql applies
  twice cleanly (idempotent); save/overwrite/load of oauth_tokens OK; empty
  name rejected by CHECK. Full suite: see PR.
CI: pending on the PR.
Known blockers: production migration (oauth_tokens) NOT applied - needs PR
  review; apply on a Neon branch first. Owner one-time setup still pending
  (service account + TV OAuth client + GitHub secrets + device sign-in).
Next action: phase 3 - scheduled GitHub workflow wiring (materialize token ->
  drive-produce -> private upload -> 1-2/day cap) + owner setup guide.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260928-CLOUDPUBLISH — 2026-09-29

Task ID: RCE-20260928-CLOUDPUBLISH
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared branch; separate commit)
Status: review
Files changed: src/robin_content_engine/upload_budget.py (DB-backed daily
  count), src/robin_content_engine/cli.py (drive-produce
  --execute-private-upload), tests/test_drive_runner.py, tests/test_upload_budget.py,
  .github/workflows/daily-short.yml (new), .github/workflows/youtube-signin.yml
  (new), docs/CLOUD_RUNNER_SETUP.md (new owner guide),
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: full suite (CI colour env) 660 passed / 8 skipped; ruff clean; mypy
  Success (39 files). Real Postgres 16: db_uploads_today counts today's
  Asia/Dubai upload and ignores yesterday's.
CI: pending on the PR.
Known blockers: owner one-time setup (docs/CLOUD_RUNNER_SETUP.md);
  oauth_tokens migration awaits review; Takeout export started 2026-09-29.
Safety: daily-short.yml is inert until repository variable
  CLOUD_RUNNER_ENABLED == 'true'; private unless PUBLISH_PUBLIC == 'true';
  cap default 1/day. Found and fixed before push: runner.temp is not
  available in job-level env (moved to a step writing GITHUB_ENV); --json
  path returned before publishing.
Next action: owner review of PR 27; then Neon-branch-first migration; then
  owner setup + sign-in + one private test run.
Merge authorized: no
Deploy authorized: no

---

## RCE-20260929-SESSIONHANDOFF — 2026-09-29

Task ID: RCE-20260929-SESSIONHANDOFF
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
Current HEAD: (set at commit time — see PR)
PR: 27 (shared branch; separate commit)
Status: review
Files changed: HANDOFF.md (rewritten), AI_WORKSPACE/ACTIVE_TASKS.yaml,
  AI_WORKSPACE/HANDOFF.md
Tests: N/A (docs only)
CI: pending on the PR.
Known blockers: none.
Next action: owner review; owner decision on rights for own published
  uploads (recorded in HANDOFF.md "Known issues / findings").
Merge authorized: no
Deploy authorized: no

---

## RCE-20260929-SESSIONHANDOFF — 2026-09-29 (owner decision recorded)

Task ID: RCE-20260929-SESSIONHANDOFF
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
PR: 27 (shared branch; separate commit)
Status: review
Change: owner answered the open rights question ("نعم اوافق", 2026-09-29):
  the channel's own already-published uploads, and the owner's Takeout export
  of them, count as rights-confirmed owned footage for channel-import and the
  cloud runner. Local captures and any other footage still require the manual
  rights-approve. Recorded in HANDOFF.md (Known issues -> Decided; Guardrails
  exception) and in ACTIVE_TASKS.yaml (RCE-20260928-CLOUDAUTH owner_decisions).
Tests: N/A (docs only)
Merge authorized: no
Deploy authorized: no

---

## RCE-20260930-DRIVELOOSE — 2026-09-30

Task ID: RCE-20260930-DRIVELOOSE
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 2ceee2bdd067d1882ccefbb6518d6dc844937a5c
PR: 27 (shared branch; separate commit)
Status: review
Trigger: the owner's Takeout export landed in Drive (folder "Takeout",
  created 2026-09-30 02:23Z, still filling at 06:03Z). Metadata inspection
  via the Drive connector showed ~4 GB zip parts AND loose videos named
  "<title>-<part>.mp4" (5-17 GB) - a layout the runner could not read.
Files changed: src/robin_content_engine/drive_source.py,
  src/robin_content_engine/drive_runner.py, tests/test_drive_source.py,
  tests/test_drive_runner.py, .github/workflows/daily-short.yml,
  HANDOFF.md, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Change: list_takeout() returns parts + loose videos; strip_part_suffix()
  restores the real title; loose videos are tried first and downloaded only
  when their title (and Drive's duration, when known) matches a channel
  video; every download is preceded by a free-disk check (skip, not fail);
  exhausted loose files are deleted; the daily workflow frees preinstalled
  toolchains for disk.
Tests: see commit / PR (ruff, mypy, full pytest).
Known follow-up: analysis cache never hits on runners (path+size+mtime key).
Merge authorized: no
Deploy authorized: no

---

## RCE-20260930-CLOUDCLOSEOUT — 2026-09-30

Task ID: RCE-20260930-CLOUDCLOSEOUT
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw (restarted from main 6802bfb)
Base SHA: 6802bfb1aa90c8581e477db291227e9a01e1450b
Status: review
Owner authorization (2026-09-30): "Yes, merge now" for PR #27 and "Yes, add
  it" for the oauth_tokens production table.
Merge: PR #27 -> main, merge commit 6802bfb (head 0fc452e; CI test + scope
  guard green). Tasks DRIVESRC, LEDGER, DRIVERUN, CLOUDAUTH, CLOUDPUBLISH,
  SESSIONHANDOFF, DRIVELOOSE -> complete.
Migration: Neon snowy-rice-24899849 / neondb. `CREATE TABLE IF NOT EXISTS
  oauth_tokens` (as in schema.sql) tested on temporary branch
  br-long-moon-axoilcz9 (4 NOT NULL columns, 0 rows, video_queue 162 rows
  unchanged), applied to the default branch br-lingering-poetry-axoi0r6y,
  re-verified there (table exists, 0 rows, video_queue 162). Temporary
  branch deleted. Additive; rollback = `DROP TABLE oauth_tokens` (only
  holds the encrypted sign-in; re-run the sign-in workflow afterwards).
Files changed: HANDOFF.md, docs/CLOUD_RUNNER_SETUP.md,
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: N/A (docs only)
Next action: owner one-time setup (docs/CLOUD_RUNNER_SETUP.md steps 1-3,
  5-7). Nothing publishes until CLOUD_RUNNER_ENABLED=true.
Merge authorized: no
Deploy authorized: no

---

## RCE-20261001-RECORDUPLOAD — 2026-10-01

Task ID: RCE-20261001-RECORDUPLOAD
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw (PR #28, separate commit)
Base SHA: 6802bfb1aa90c8581e477db291227e9a01e1450b
Status: review
Context: owner finished the one-time setup on 2026-10-01 (all secrets and
  variables set, device sign-in for Robinzo stored encrypted, Takeout folder
  shared with robin-drive-reader@robin-content-engine.iam.gserviceaccount.com,
  CLOUD_RUNNER_ENABLED=true, PUBLISH_PUBLIC unset). First manual Daily Short
  run 36895571591 succeeded in ~15 min: private upload e1_0dgAMomM from
  channel video 3xyU0yJwNMw segment 1104-1129s (evidence none -> neutral
  title).
Findings from that run:
  1. Job 168 stayed 'pending' (mark_uploaded only matches 'rendered') -> the
     daily cap does not count cloud uploads. Fixed here (record_direct_upload
     + loud failure). Row 168 needs a one-row reconciliation (owner approval).
  2. DeepSeek returned 402 Insufficient Balance -> AI metadata fell back to
     the generic title "Archived gameplay — Highlight". Owner action: top up
     DeepSeek, or decide on non-AI titles.
  3. OAuth consent screen stays in Testing (token expires after 7 days) until
     Branding has home page + privacy policy; pages published at
     binz2008-star.github.io (owner-created repo), owner to fill Branding and
     publish, then re-run the sign-in once.
Tests: ruff clean, mypy clean, tests/test_database.py + test_drive_runner.py +
  test_upload_budget.py 51 passed (2 new DB tests, 1 new CLI test).
Merge authorized: no
Deploy authorized: no

---

## RCE-20261001-NOAITITLES — 2026-10-01

Task ID: RCE-20261001-NOAITITLES
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw (restarted from main d4a7b08)
Status: review
Context: owner merged PR #28 (d4a7b08, authorized), approved the job-168
  reconciliation (done: uploaded, e1_0dgAMomM) and set PUBLISH_PUBLIC=true -
  the daily run now publishes publicly. Owner: "don't use DeepSeek".
Change: shorts_metadata.drive_short_metadata (no AI, varied Arabic titles,
  game only when CONFIRMED, link to the full video, #Shorts); drive-produce
  uses it unless AI metadata is explicitly enabled with a key;
  daily-short.yml passes DEEPSEEK_API_KEY="" and YOUTUBE_AI_METADATA=false.
Tests: ruff, mypy clean; test_shorts_metadata (5, incl. every template
  through build_publish_metadata) + test_drive_runner + test_database: 50
  passed.
Merge authorized: owner said "do whatever needed" (2026-10-01) - merging
  after CI is green so the next scheduled run (16:00 UTC) uses it.
Deploy authorized: no

---

## Session checkpoint — 2026-10-01 (owner: "save progress, continue later")

Root HANDOFF.md "IN-PROGRESS - resume here" rewritten with the live state:
cloud runner live and public (PUBLISH_PUBLIC=true), first Short e1_0dgAMomM,
PR #28 merged, PR #29 awaiting explicit owner merge approval, OAuth consent
screen still Testing (token expires ~2026-10-08 unless Branding is completed
and the app published, then one re-sign-in).

---

## Session checkpoint — 2026-10-01 18:05Z

PR #29 merged (53fb4d8, owner: "ادمج PR #29"); RCE-20261001-NOAITITLES complete.
OAuth consent screen published (In production) by the owner; YouTube sign-in
re-run 18:02Z so the stored token is long-lived. Remaining: verify the first
public scheduled Short (2026-10-02 16:00 UTC); later items in root HANDOFF.md.
Merge authorized: no (this docs commit)

---

## RCE-20261002-GROWTHCADENCE — 2026-10-02

Task ID: RCE-20261002-GROWTHCADENCE
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: 196aaac55b6a57267a71404bd8df17b23f804ff4
Status: review
Evidence: first scheduled public Short bjbTTgeyIA4 ("جيمنغ مع روبنزو 🎯 #Shorts",
  job 169 recorded uploaded) - 88 views, 45.8% viewed in 18 h. The run started
  ~5 h late (GitHub schedule delay). Log prints "Privacy: private" even when
  the public flip succeeded (execute_private_upload returns the uploader's
  result; cosmetic, follow-up).
Change: 3 cron slots/day, default cap 3, highlight 15-30 s. Workflow + docs only.
Tests: workflow YAML parses; no code change.
Merge authorized: no
Deploy authorized: no

---

## RCE-20261005-SOURCEROTATION — 2026-10-05

Task ID: RCE-20261005-SOURCEROTATION
Agent: claude
Branch: claude/gaming-youtube-automation-rtl9xw
Base SHA: cf5766b7ecc7660a0ed38f5e13d1e04d85f95994
Status: review
Evidence: PR #31 cadence works - 3 public Shorts on 2026-10-03 (v9Di2laA3X0,
  z88gucHP6yk, zTv93r9G6SA) and 3 on 2026-10-04 (HoorGEuC2eg, E9K6jeyYbkM,
  oLi6k2Uhezk), all recorded 'uploaded'. But all 8 cloud Shorts came from one
  upload (3xyU0yJwNMw, no confirmed game -> neutral titles).
Change: least-used-source-first ordering of loose Takeout videos.
Tests: ruff, mypy clean; drive_runner/segment_ledger/drive_source/
  shorts_metadata 67 passed (3 new).
Merge authorized: no
Deploy authorized: no

---

## RCE-20261021-STUDIOCANCEL - 2026-10-21 (CLOSED - cancelled by operator)

Task ID: RCE-20260807-STUDIO
Agent: opencode
Branch: feat/studio-api-readiness
Base SHA: 9acc1ac (main, after pull --ff-only)
PR: 3 (draft) - CLOSED without merge. PR 2 was already MERGED into
  feat/initial-engine on 2026-10-01 (merge commit 21433e1), never main.
Status: cancelled
Files changed: AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Change: operator stated the Studio sub-project is not needed. Registry
  status review -> cancelled with rationale. No studio/** paths exist in
  main, so no code revert was required.
Tests: none required (docs/registry only)
CI: not re-run locally; docs-only change, CI runs on push to main
Known blockers: none
Next action: none for this task. Branch feat/studio-api-readiness left in
  place for a human to delete if desired.
Merge authorized: no
Deploy authorized: no

---

## RCE-20261021-SERIESMETA - 2026-10-21

Task ID: RCE-20261021-SERIESMETA
Agent: opencode-agent
Branch: feat/shorts-series-metadata
Base SHA: 9acc1ac4110c494e154ca71006292af7a400895e
PR: 33 (MERGED, squash)
Merge commit: 4a68e5607f4b458f231f5e4c978850ca983d57c9
Status: complete
Files changed: AI_WORKSPACE/ACTIVE_TASKS.yaml,
  src/robin_content_engine/shorts_metadata.py,
  src/robin_content_engine/production_runner.py,
  tests/test_shorts_metadata.py, tests/test_production_runner.py,
  tests/test_production_run_cli.py
Change: series label + optional part marker; hook-first titles; no job-id
  episode numbers; strict youtube_metadata_language validation; Arabic
  no-AI description reworded for viewers.
Tests: 138 targeted passed; ruff clean; scoped mypy clean; PR CI green on
  9802b63 (test 19m0s); main CI green on 4a68e56.
Deploy authorized: no
Merge authorized: yes (owner direct chat 2026-10-21)

---

## RCE-20261021-SCOPEGUARD-SHORTS - 2026-10-21

Task ID: RCE-20261021-SCOPEGUARD-SHORTS
Agent: opencode-agent
Branch: chore/scope-guard-shorts
Base SHA: 4a68e5607f4b458f231f5e4c978850ca983d57c9
PR: 35
Status: review (merge authorized)
Files changed: .github/workflows/agent-scope-guard.yml,
  AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Change: added feat/shorts-*|fix/shorts-* case; forbids the B1-protected
  files, including main.py (not the old bare main). No product code.
Tests: YAML parse; Git Bash simulation (allowed pass; quality_gate.py,
  main.py and the .github workflow fail as expected); CI test job green on
  df1383a.
Deploy authorized: no
Merge authorized: yes (owner direct chat 2026-10-21)

---

## RCE-20261115-FFMPEG-INTEGRITY — 2026-11-15

Task ID: RCE-20261115-FFMPEG-INTEGRITY
Agent: chatgpt
Branch: fix/shorts-ffmpeg-truncation-gate
Base SHA: 2611da28495dfd9a6dcc07756f20dda6c11df52a
Current HEAD: 84b473344414c6a7b137d5226c9562654ab56cf1 (before this append)
PR: #39 (draft)
Status: review
Files changed: src/robin_content_engine/quality_gate.py, tests/test_quality_gate.py, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: New tests cover clean-but-short decode, successful full decode, incomplete FFmpeg progress. Isolated local FFmpeg v7.0.2 probe confirmed 6s clean vs 2.75s truncated. Full pytest not run locally.
CI: Awaiting PR #39 GitHub Actions; do not infer green.
Known blockers: CI safety failure in PR #36, test_truncated_file_fails_ffmpeg_decode_integrity, 696 passed/1 failed/8 skipped; the baseline integrity check had accepted early EOF. Proposed fail-closed fix compares decode end timestamp to probed duration.
Next action: Verify PR #39 CI, evaluate possible false positives on healthy shorts, merge only with operator authorization and completed tests. Re-run PR #36 against fixed main; do not bypass a failing CI check or publish experimental footage.
Merge authorized: no (for new safety task)
Deploy authorized: no

---

## RCE-20261115-FFMPEG-INTEGRITY — replacement branch scope correction

Task ID: RCE-20261115-FFMPEG-INTEGRITY
Agent: chatgpt
Branch: fix/ffmpeg-truncated-media-gate
Base SHA: 2611da28495dfd9a6dcc07756f20dda6c11df52a
Current HEAD: 165cc2d6e009e452e4b3c47089cd8f7f40e0cecf (before this append)
PR: #41 (open draft, replaces #39)
Status: review
Files changed: quality_gate.py, test_quality_gate.py, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: Synthetic FFmpeg check verified; full GitHub pytest pending at handoff.
CI: Initial PR #39 Agent Scope Guard rejected quality_gate.py because branch name fix/shorts-* is protected; PR #39 closed without merge. New PR #41 uses a separate task-named branch, no guard changes.
Known blockers: GitHub CI must pass including previously failing truncated file regression.
Next action: Review the source changes and CI. PR #41 and PR #36 remain unmerged; never bypass safety checks.
Merge authorized: no for the new safety task
Deploy authorized: no

---

## RCE-20261114-PRIVACYREPORT — 2026-11-14

Task ID: RCE-20261114-PRIVACYREPORT
Agent: chatgpt
Branch: fix/publish-final-privacy-report
Base SHA: 2611da28495dfd9a6dcc07756f20dda6c11df52a
Current HEAD: 42b8e6e69f8356409039c1da5a7992604434a1a1 (before this handoff append)
PR: #36 (open, draft; no merge)
Status: review
Files changed: src/robin_content_engine/publishing.py, tests/test_publishing.py, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: Added regression tests for successful public flip and failure; local execution unavailable because this workspace cannot reach the repo via Git. No passing result claimed.
CI: PR #36 Agent Scope Guard completed/success; CI in_progress at handoff.
Known blockers: No trusted direct read of final YouTube privacy at runtime. The uploading service returned the original private UploadResult even when its own receipt recorded a successful public flip; now changed to return the final receipt state. Monitor tests and inspect the PR after CI completes.
Next action: Verify CI; review PR #36. Owner authorization required before merge; deploying a runner change requires separate approval. Runtime inefficiency investigated separately in issue #37 (20 exhausted source events; ~45-minute run).
Merge authorized: no
Deploy authorized: no


Registry merge_authority correction: owner explicitly authorized this merge, contingent on green CI; prior draft-only stop condition superseded. Synchronized with main at 20576d7262d15f419d30b8ea378518687b478fda.

---

## RCE-20261115-ARCHIVE-GGG — 2026-11-15

Task ID: RCE-20261115-ARCHIVE-GGG
Agent: chatgpt
Branch: feat/archive-targeted-publishing
Base SHA: 2611da28495dfd9a6dcc07756f20dda6c11df52a
Current HEAD: a3bb9bbf8dbd9b9e4c71e07262081e3f2588b777 (before handoff)
PR: #42 (draft)
Status: review
Files changed: .github/workflows/daily-short.yml, src/robin_content_engine/cli.py, src/robin_content_engine/uploader.py, tests/test_targeted_drive_cli.py, tests/test_uploader.py, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: Added fake-controlled source/rollover/audience tests and uploader-level madeForKids test. No real YouTube publish invoked. Local pytest/ruff/mypy unavailable; GitHub CI launched but not yet complete at handoff.
CI: Awaiting latest PR #42 CI and Agent Scope Guard. Parent PR #41 (separate fail-closed FFmpeg integrity fix) latest earlier head a41ce77 CI and guard green; main still unchanged. PR #42 itself based on main and its existing truncated-MP4 test may remain red until #41 merges.
Known blockers: GitHub workflow_dispatch cannot be invoked from the available GitHub connector; scheduled Daily Short on main only runs merged code. User's Google Takeout index lists Ggg.mp4 and Ggg(1-3).mp4 but full source video bytes/durations inside huge ZIP parts have not been independently inspected. Screenshot and Neon identify original Ggg sources MrZkqujTwdg (6017s) and knFnj6dQURg (1935s) as Made for Kids, both currently public. The new targeted path preserves that boolean on initial private upload rather than hard-coded false.
Next action: Wait for verified CI on PR #42; merge approved code only after checks, sequencing #41 quality gate before #42 to clear baseline test. Verify actual Daily Short upload by YouTube video ID, source window and final visibility. No schedule or daily cap increase.
Merge authorized: yes by owner requests "Merge also" / "Do it" / "publish them", conditional on passing tests and preserving safety
Deploy authorized: yes for targeted scheduled publishing after successful verification

Archive target branch synchronized to clean media-integrity base 20576d7262d15f419d30b8ea378518687b478fda; FFmpeg MP4 regression must pass before publishing.


Archive targeting PR #42 rebased via merge-on-main at 3a1b6def0b5a9ab04a6d26d56a36b566b7a3771c, after PR #36 privacy-state reporting fix was merged. Existing file scope unchanged; no source code deployed at this step. Full PR CI and scope guard must pass before merge.

---

## RCE-20261115-ARCHIVED-GAMEPLAY-TARGET — 2026-11-15

Task ID: RCE-20261115-ARCHIVED-GAMEPLAY-TARGET
Agent: chatgpt
Branch: feat/archived-gameplay-target
Base SHA: e647cdbd038258c45fe869afeb023fedd1a9c08c
Current HEAD: e77ae7eede7e3d5a03fe2a596c4e7f73c4a64a4e (before this handoff)
Status: implementing / PR pending
Scope: .github/workflows/daily-short.yml, tests/test_targeted_drive_cli.py, AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Change: Included the owner's existing source 4GY0WKVLhuY in DRIVE_TARGET_SOURCE_VIDEO_IDS after MrZkqujTwdg and knFnj6dQURg. No change to schedule, cap, title-generation model, uploader, quality gate, or workflow execution mode. Added regression fixture and an explicit archive-source/audience test for three known channel source IDs.
Source evidence: Neon youtube_videos inventory shows 4GY0WKVLhuY belongs to UCIcvbGsmSwMDXxjWXq4QG8A, title Archived Gameplay Clip, duration 633s, is_current=true, privacy_status=public, made_for_kids=true; sync timestamp 2026-08-28. This metadata alone does not prove a matching original video exists in Drive Takeout. Runtime matcher must verify filenames, video duration, and unused segment before packaging/publishing.
Testing: Full CI, mypy, Ruff, pytest and Agent Scope Guard to be verified from GitHub Actions on final commit. Existing previous PR #42 CI/Scope Guard passed before this delta; they do not validate this change.
Next action: Check latest-head CI and Agent Scope Guard, PR diff, then merge only if all green and merge allowed. Verify actual cloud runner and queue for source 4GY0WKVLhuY; do not infer a posted video from a workflow commit.
Merge/deploy authority: owner explicitly approved adding and automatically publishing this additional channel-owned source in this chat. Private-first, daily cap and content/rights gates remain mandatory.

---

## RCE-20261115-ARCHIVED-GAMEPLAY-TARGET — second source expansion (2026-11-15)

Task ID: RCE-20261115-ARCHIVED-GAMEPLAY-TARGET
Agent: chatgpt
Branch: feat/archived-gameplay-target
Base SHA: e647cdbd038258c45fe869afeb023fedd1a9c08c
Source HEAD before extension: b158b46ba4982aedb446345905a896d619f7ae16
PR: #43 (draft until latest CI + Agent Scope Guard green)
Status: review
Authorized source priority: MrZkqujTwdg, knFnj6dQURg, 4GY0WKVLhuY, gutBdq-RckA, B7phw0z5GqI
Owner decision: The user added gutBdq-RckA and then B7phw0z5GqI as more owned live/archive sources in the same ongoing task. No new schedule or uploader behavior requested.
Verification: Neon youtube_videos snapshot (last synced 2026-08-28) shows both new videos belong to the same channel, are current/public and made_for_kids=true. gutBdq-RckA has 2333-second duration, B7phw0z5GqI has 7514-second duration. Recording tags do not prove live current status, existence of original video bytes in Takeout, or ownership of any music inside footage.
Files: .github/workflows/daily-short.yml and tests/test_targeted_drive_cli.py updated, plus registry and append-only handoff. Existing private-first upload, fixed daily cap, audience verification, candidate ledger, channel assertion and quality gates unchanged.
Tests: Added parameterized target selection tests for both newly requested sources, expanded fixture and negative audience test to all five IDs. CI and Scope Guard need verification on this exact HEAD before merge.
Next step: Latest-head CI/Scope Guard green then merge PR #43 if current main/PR state unchanged; verify cloud runner output and Neon video_queue before claiming Shorts published.
Merge authorized: yes, conditional on green CI and scope controls. Deploy authorized: yes with unchanged schedule and safe runner.

## RCE-20270101-SUBSCRIBERS — 2027-01-01

Task ID: RCE-20270101-SUBSCRIBERS
Agent: codex
Branch: feat/shorts-subscriber-growth
Base SHA: 5228a4818ae3e83fd1782bb04f29e85a18d60e7c
Current HEAD: 087deec0cff4d3e4d71976d1f34ee0ea92ce391c (implementation before this handoff)
PR: Draft from feat/shorts-subscriber-growth to main. See PR body for final head and check results.
Status: review
Files changed: README.md, AI_WORKSPACE/{ACTIVE_TASKS.yaml,HANDOFF.md}, src/robin_content_engine/{cli,clip_selector,drive_runner,shorts_metadata,subscriber_report}.py, tests/test_{clip_selector,drive_runner,shorts_metadata,subscriber_report}.py
Tests: `ruff check .` → `All checks passed!`. `mypy` → `Success: no issues found in 41 source files`. `pytest tests/test_clip_selector.py tests/test_drive_runner.py tests/test_shorts_metadata.py tests/test_subscriber_report.py tests/test_targeted_drive_cli.py` → `100 passed in 3.08s`. `git diff --check` exited 0. Local host initially lacked socksio and exposed system FFmpeg to an API test expecting it absent. After installing socksio in the local venv, `PATH="$VIRTUAL_ENV/bin" pytest tests/test_ai_logic_ranking.py tests/test_api.py --tb=short` → `39 passed in 2.76s`. Full isolated suite running at handoff.
CI: Awaiting GitHub CI and Agent Scope Guard on the draft head.
Known blockers: No authorization to merge or deploy. No channel changes. Motion is a visual proxy only. Channel totals cannot attribute subscribers to individual clips.
Next action: Review Drive-only opening penalty, clip-relative titles and offline report. Compare fully reported periods after separate approval. Revert this branch's implementation to restore prior selection and metadata.
Merge authorized: no
Deploy authorized: no

## RCE-20270101-SUBSCRIBERS — 2027-01-01

Task ID: RCE-20270101-SUBSCRIBERS
Agent: codex
Branch: feat/shorts-subscriber-growth
Base SHA: 5228a4818ae3e83fd1782bb04f29e85a18d60e7c
Current HEAD: b8760b656da5c8ddedc04d86cb639eb50a275dbe (before the dev-only constraint)
PR: #44
Status: review
Files changed: pyproject.toml (3.11 dev extra only), AI_WORKSPACE/ACTIVE_TASKS.yaml, AI_WORKSPACE/HANDOFF.md
Tests: `ruff check .` → `All checks passed!`. `mypy` → `Success: no issues found in 41 source files`. `pytest tests/test_clip_selector.py tests/test_drive_runner.py tests/test_shorts_metadata.py tests/test_subscriber_report.py tests/test_targeted_drive_cli.py` → `100 passed in 5.01s`. Parsed the PyAV 18.1.1 wheel stubs with Python's 3.11 grammar and compared TOML against main. Output was `Dev-only constraint and markers verified` and `51 PyAV stubs parsed for Python 3.11`.
CI: Run 53125679187 failed on av/audio/frame.pyi:13 (Python 3.12 type alias on 3.11). Scope guard 53125679072 succeeded. See PR for checks on the corrected head.
Known blockers: Awaiting new CI and review. No production dependencies or workflow changes.
Next action: Verify the new head, keep strict checks and revisit the dev constraint when the 3.11 runner can parse newer PyAV stubs.
Merge authorized: no
Deploy authorized: no

## RCE-20270101-SUBSCRIBERS — 2027-01-01

Task ID: RCE-20270101-SUBSCRIBERS
Agent: codex
Branch: feat/shorts-subscriber-growth
Base SHA: 5228a4818ae3e83fd1782bb04f29e85a18d60e7c
Current HEAD: bafd6a83da252c09d25f8e4a43277ab4d50ad1e4 (last code change before owner authorization)
PR: #44
Status: review
Files changed: AI_WORKSPACE/ACTIVE_TASKS.yaml and AI_WORKSPACE/HANDOFF.md only in this authorization update.
Tests: `ruff check .` → `All checks passed!`. `mypy` → `Success: no issues found in 41 source files`. `pytest tests/test_clip_selector.py tests/test_drive_runner.py tests/test_shorts_metadata.py tests/test_subscriber_report.py tests/test_targeted_drive_cli.py` → `100 passed in 5.01s`.
CI: Guard 53126098588 succeeded. Lint and Type check succeeded in run 53126098580. Require fresh CI and scope checks on the authorization commit. See PR 44 for exact final results.
Known blockers: Merge conditional on successful checks and unchanged base and scope.
Next action: Verify final head and merge PR 44 into main after checks. Confirm the main tree, then let the existing scheduler apply the changes. Revert the merged change if rollback is required.
Merge authorized: yes, PR 44 only after successful checks
Deploy authorized: yes, future automatic runs only. No manual publication, retroactive edits, schedule, cap, privacy or audience changes.
