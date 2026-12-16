# Initial task message for Session 4652

Read the prior agent task from the durable handoff (research/HANDOFF.md §9, Session 4651 -> written for Session 4652) and complete the cycle. Then update the handoff and write a clear initial task message for the next agent (Session 4653).

Standard verification cycle: git fetch origin main; confirm state; parse campaign_state.json; re-derive panel counts; rebuild panel_v1.2.csv byte-identical; parse ledgers live; correct last_verified_head if stale (this session verified HEAD 4e954b0e71ad68306d30897eef1b6a0797ab03e4). Update campaign_state.json current_session 4651->4652, next_session 4652->4653. Keep rolling-10 notes. No new E-row. Commit and push.
