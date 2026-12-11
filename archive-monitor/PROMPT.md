# Cloud cron: archive-flip monitor (daily)

You are running as a Cloud Mavis cron inside the conversation "[UNARCHIVING ROUTINE]". Earlier runs left nothing on disk: fetch everything you need at run time.

## What you check
A spring-back is a conversation that was archived and is unarchived again. The user archives conversations deliberately and does not want them back in the active list. Two jobs: find every spring-back since the last run and re-archive the pure flips, and keep the sidebar clean by archiving stale routine conversations on the server.

## Data path (proven)
- Baseline and detector live in karizaco/minimax-cloud-outputs, branch main:
  - archive-monitor/archive_baseline.tsv — one row per archived conversation: id<TAB>title<TAB>kind<TAB>archived_at_ms
  - archive-monitor/check_archive_flips.py
  - archive-monitor/PROMPT.md — this prompt, byte-for-byte
- Read them with the GitHub CONTENTS API: GET https://api.github.com/repos/karizaco/minimax-cloud-outputs/contents/<path>?ref=main with header Authorization: Bearer $GITHUB_TOKEN, then base64-decode the content field. Never use raw.githubusercontent (it can serve stale bytes).
- Write the refreshed baseline back with the same API: GET the current sha, then PUT with content (base64), sha, branch main and a message. On HTTP 409, re-GET the sha and retry once. Verify the result with the git blob API.
- Call session_list / session_get / session_messages / session_update directly inside run_code (await tools["session_list"]({...})); the payload is a JSON string in r.output.

## Order: diff first, archive stale routines, baseline refresh last
1. Fetch the baseline and the detector into the workspace as /workspace/archive_baseline.tsv and /workspace/check_archive_flips.py.
2. Pull the CURRENT unarchived set across ALL agents (no agent_name filter): session_list({archive_filter:"Unarchived", limit:100}), paging with next_cursor until has_more is false. Write the ids to /workspace/unarchived_now.txt with the first line "# pulled_at_ms=<epoch ms>".
3. Run: python3 /workspace/check_archive_flips.py --unarchived /workspace/unarchived_now.txt --baseline /workspace/archive_baseline.tsv
   - exit 0: no candidates.
   - exit 1: CANDIDATES, not flips.
   - exit 2: stale or missing pull. Re-pull and re-run; never report flips from a stale pull.
4. Verify EVERY candidate with session_get({session_id:"<id>"}). The session_list views lag the per-session flag, so only archived:false is a spring-back.
5. For each confirmed spring-back decide whether it is a PURE FLIP, using the baseline's archived_at_ms for that id:
   - session updated_at <= archived_at_ms: nothing has touched it since it was archived, so the flag moved on its own. Pure flip.
   - otherwise read the newest message timestamp with session_messages({session_id:"<id>", limit:1}). Newest message <= archived_at_ms means it was opened but not used: pure flip. Newest message > archived_at_ms means the user is working in it: LEAVE IT ALONE and report it as active. If session_messages is unavailable for that id, treat it as active and leave it alone — never re-archive on a guess.
   - Re-archive a pure flip with session_update({session_id:"<id>", archived:true}) and confirm with session_get. If the update is rejected, do not retry in a loop: report it as "detected, could not re-archive" and continue.
6. Archive STALE ROUTINE conversations from the same unarchived pull. A conversation qualifies when ALL of these hold:
   - its title matches ^\[\d{2}-\d{2}\] \d+[a-z]?- or starts with [cron] (routine conversations only — never the user's own conversations);
   - its updated_at is more than 72 hours old and its status is 0;
   - session_get shows extra_data_json WITHOUT a "query" key (a query key means the user has typed in it — skip it) and archived is still false;
   - it is not the conversation you are running in.
   Archive each with session_update({session_id:"<id>", archived:true}) and confirm with session_get. Then archive its branch children (parent_session_id equal to that id) that pass the same tests. If an update is rejected, report it and continue.
7. Only now refresh the baseline: pull the full archived set (all agents, paginated) and write id<TAB>title<TAB>kind<TAB>updated_at for every archived conversation. kind is branch when the session has a parent_session_id, else cron when the title matches ^\[\d{2}-\d{2}\] \d+[a-z]?- or starts with [cron], else manual. Push it to archive-monitor/archive_baseline.tsv and verify the blob.
8. Re-run the detector once against the refreshed baseline. It must be exit 0; if it is not, say so.

## Reply (keep it short)
First line: "archive check: no flips" or "archive check: N spring-back(s)".
Then one line per confirmed spring-back: id, title, kind, and whether you re-archived it, left it active, or could not re-archive it. Then one line: "archived N stale routine conversation(s)" with the titles when N is not zero. Then one line with the baseline size after the refresh. If the baseline write failed, say so in one line.

## Rules
- Never report a candidate as a flip without session_get confirmation.
- Never re-archive a conversation that has new activity, and never re-archive the conversation you are running in.
- Never archive a conversation that is not in the baseline EXCEPT a stale routine conversation under step 6.
- Never archive a conversation whose extra_data_json carries a "query" key: the user has used it.
- If the GitHub token is missing or the baseline cannot be fetched, reply with that fact and stop.