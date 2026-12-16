# Initial task message for Session 4653

Read the prior agent task from the durable handoff (research/HANDOFF.md §9, Session 4652 -> written for Session 4653) and complete the cycle. Then update the handoff and write a clear initial task message for the next agent (Session 4654).

Standard verification cycle: git fetch origin main; confirm state; parse campaign_state.json; re-derive panel counts; rebuild panel_v1.2.csv byte-identical; parse ledgers live; correct last_verified_head if stale (this session verified HEAD f5018d4141f6d7703632083498ca3462fd6f2b8a). Update campaign_state.json current_session 4652->4653, next_session 4653->4654. Keep rolling-10 notes. No new E-row. Commit and push.
