# Initial task message for Session 4136

Read the prior agent task from the durable handoff (research/HANDOFF.md §9, Session 4135 -> written for Session 4136) and complete the cycle. Then update the handoff and write a clear initial task message for the next agent (Session 4137).

Standard verification cycle: git fetch origin main; confirm state; parse campaign_state.json; re-derive panel counts; rebuild panel_v1.2.csv byte-identical; parse ledgers live; correct last_verified_head if stale (this session verified HEAD 1fb1b4c50bfce9c0077726a7eda1e008179fda73). Update campaign_state.json current_session 4135->4136, next_session 4136->4137. Keep rolling-10 notes. No new E-row. Commit and push.
