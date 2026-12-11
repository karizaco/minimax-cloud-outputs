# archive-monitor

Daily server-side archive hygiene for Mavis conversations.

- Task: `472920884019389` (`archive-flip-monitor-daily`), `30 7 * * *` America/New_York
- Runs in conversation `[UNARCHIVING ROUTINE]` (`464468731576497`)
- Prompt: `PROMPT.md` — byte-identical to the deployed prompt; verify with SHA-256
- Baseline: `archive_baseline.tsv` — every archived conversation, `id<TAB>title<TAB>kind<TAB>archived_at_ms`
- Detector: `check_archive_flips.py` — exit 0 clean / 1 candidates / 2 stale pull

## Two jobs

1. **Spring-backs** — conversations that were archived and are unarchived again. Diff the current unarchived set against the baseline, confirm each candidate with `session_get` (the list views lag), re-archive only pure flips, report anything with new activity.
2. **Stale routines** — finished routine conversations (cron-titled, untouched for 72 h, no user query in `extra_data_json`) are archived on the server, so the sidebar stays clean even when the app loses its own archive state.

## Why the server flag

On 2026-12-11 the user lost 34 archived conversations: the app rebuilt its list and they came back, because the server had never recorded them as archived. The server flag is the durable one and the sidebar honours it.

## History

- 2026-11-21 → 2026-12-07: 8-hourly self-reminder monitor; 382 tracked archives, 0 spring-backs; deleted at the user's request.
- 2026-12-11: re-created as a daily cron; baseline and detector moved here; full baseline seeded.
- 2026-12-11: extended with the stale-routine rule (72 h, skip anything the user has typed in).