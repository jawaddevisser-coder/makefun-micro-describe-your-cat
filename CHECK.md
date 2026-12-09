# CHECK.md — local test results

Date: 2026-12-09 (WIB). Entry: `main.py` (Python 3, stdlib only).

## The line

> Biscuit, my nine-kilo tabby, wakes me at 4 a.m. by sitting on my chest, then shoves the ficus off its stand and steals the chair I was about to sit in.

- 151 characters, one line, no line break, not only whitespace — passes the
  gate (1–200 UTF-8 characters) via the `validate()` check in `main.py`.

## Determinism (read-only copy, user `nobody`, cwd `/`)

- Copied the entry to `/tmp/dyc-test`, made it read-only (`chmod -R a-w`,
  then `a+rX` so `nobody` can traverse/read it).
- Run 1: `runuser -u nobody -- env MAKEFUN_OUTPUT_DIR=/tmp/dyc-out python3 /tmp/dyc-test/main.py` → exit 0.
- Run 2: same command again, same output dir → exit 0.
- Both runs wrote `/tmp/dyc-out/entry.txt` with sha256
  `14b7c87494905f706d6af6aa708ab7c2a8ea3a07e067fc787475921ea16de4b1` —
  byte-identical.

## No-network run

- `unshare -n runuser -u nobody -- env MAKEFUN_OUTPUT_DIR=/tmp/dyc-out python3 /tmp/dyc-test/main.py` → exit 0, same sha256
  `14b7c87494905f706d6af6aa708ab7c2a8ea3a07e067fc787475921ea16de4b1`.

## Kit check

- `node cli/makefun.mjs check --repo <entry-dir> --worktree` from the kit
  folder, 2026-12-09 ~09:36 WIB: **4 passed, 1 failed, 14 skipped,
  5 checked at submission**.
- Passed: `competition_open`, `snapshot` (8 files, 9,558 bytes after the
  `__pycache__` cleanup below), `license_osi` (MIT), `entrypoint`
  (main.py → python3.13).
- Failed: `transcripts_present` only — no transcripts bundle was given to
  `check`, because bundling is the coordinator's step (this builder was
  told not to bundle). All transcript-dependent checks (`thinking_*`,
  `transcripts_recorded`, `transcripts_run_record`) skipped for the same
  reason. Expected to pass once the coordinator bundles and re-checks
  with `--transcripts`.
- At submission (not checkable locally): `repo_public`, `repo_owner`
  (owner.json present with the entry wallet), `repo_created_after_open`,
  `commit_in_repo`, `duplicate_snapshot` — for the coordinator at submit
  time.
