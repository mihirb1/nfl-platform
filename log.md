## Day 1 (Nov 17)
Done: DuckDB setup, SQL basics — SELECT/WHERE/ORDER BY/LIMIT/COUNT/MAX/BETWEEN, GROUP BY/HAVING, inner and left joins.
Learned: SQL basics, GROUP BY, joins.
Struggled: Wanted a faster pace. Confidence: 4/5 basics, 3/5 joins. Next: NFL project setup.

## Day 2 (Nov 23-24, one session past midnight)
Done: NFL project setup (venv, requirements.txt, .gitignore, GitHub), loaded 2025 plays into DuckDB (48,771 rows, idempotent with CREATE OR REPLACE), explored columns, checked game_id + play_id uniqueness.
Learned: Parquet is columnar. A DuckDB file holds tables. play_id is unique within a game but has gaps (not a running count). Text values need single quotes in SQL.
Struggled / avoided: window functions and LeetCode. Felt low after the Databricks rejection, but did the work anyway. Deleted Polymarket.
Confidence: 3/5. Next: LeetCode starts, then star schema design.

## Day 3 (Nov 24-25)
Done: Checked game_id + play_id is unique. Window functions: SUM() OVER (PARTITION BY), running totals, ROW_NUMBER, RANK, DENSE_RANK. LeetCode Decode Ways (redo, with hints).
Learned: PARTITION BY splits like GROUP BY but keeps rows. ORDER BY inside OVER makes running totals. ROW_NUMBER is always unique; RANK skips after ties; DENSE_RANK doesn't. AND binds tighter than OR, so use parentheses. Text values are case-sensitive ('ARI'). Test tiny inputs by hand before coding.
Struggled: Nov 24 was an off day (distracted). Lost money gambling and worried about it. Confidence: windows 3/5. Next: Step 6 (CTE filter), Python, star schema.

## Day 4 (Nov 26)
Done: Python dicts, .get(), edge cases. LeetCode Coin Change redo (clean, ~10 min). Window Step 6 (CTE + DENSE_RANK, why WHERE can't filter on windows, ties). Star schema intro.
Learned: dict .get() accumulation, CTE filter on window functions, case sensitivity in text.
Struggled: Stressed, late night. Confidence: 4/5. Next: Python functions, Dijkstra, star schema.

## Day 5 (Nov 27)
Done: Python functions, raise ValueError, Team class. LeetCode Network Delay Time (Dijkstra redo). SQL: avg yards per team, best game per team, LAG change. Star schema: facts vs dimensions, PK/FK, built dim_team (32 teams).
Learned: Dijkstra = always process the closest unfinished node, min-heap of (distance, node), skip stale entries, O(E log V). "Change" = current minus previous. Use raise, not return, for errors. One WITH, then commas for chained CTEs. posteam is NULL on non-play rows (kickoffs, timeouts), and a primary key can't be NULL because it must uniquely identify each row.
Struggled: graphs are new; hints sometimes frustrated me. Confidence: 4/5. Next: DDIA Ch 1, then Saturday deep block (dim_game, dim_player, fact_plays).

## Day 6 (Nov 29)
Done: DDIA Ch 1 intro + Reliability. SQL 3a/3b/3c — top teams by yards, BUF running total (7219 over 19 games), best game per team (32 rows, BUF 502). Item 4 deferred.
Learned: LIMIT 5 for top-N, ROW_NUMBER() + = 1 for best-per-group (RANK() works only with no tie at top).
Struggled: Item 4 deferred, career messages still overdue. Next: Week 2 review, item 4.

## Day 7 (Nov 29)
Done: Light day — Week 2 review, 2 SQL blank-page redos planned. Completion not logged.
Next: LC 743 redo, Python, item 4.

## Day 8 (Nov 30)
Done: LC 743 redo blank page, 9 min, solved alone — now owned. Python chunk 1: get_team_yards('BUF') = 7219. Chunk 2: Team class, per-opponent yards (16 opponents, total 7219). P-964 deferred 8-12 months.
Learned: Params send values as data, not SQL code. fetchall() returns a list of tuples, single value is [0][0].
Struggled: Overnight session, late. Next: DDIA Ch 1 finish, item 4.

## Day 9 (Dec 1)
Done: Nothing logged — carried whole to Day 10.
Next: DDIA Ch 1 finish, item 4, diagnostic part 2.

## Day 10 (Dec 2)
Done: DDIA Ch 1 finished (Twitter fan-out: read path fetches posts of people you follow, write path pushes to followers' caches). Item 4a: dim_game built — 285 games, game_id PK. Chunk-3 + LC 128 redo skipped by decision.
Learned: Read-path vs write-path fan-out.
Struggled: Had to wake early, planned weekend catch-up. Next: Item 4b-4g, DDIA Ch 2, diagnostic part 2.

## Day 11-12 (Dec 3-4)
Done: Nothing logged — carried whole to Dec 5.
Next: Item 4b-4g, DDIA Ch 2, diagnostic part 2.

## Day 13-14 (Dec 4-5)
Done: Built dim_game (285 games), dim_player (611 players), fact_plays (48,771 plays, PK game_id + play_id). FK integrity checks (0 orphans), row-count checks (48,771 / 285 / 611 / 32), rerunnable build_schema.py, pytest 6/6 passed. Diagnostic: LC 1679, 1448, 1343 — all solved in ~5 min each.
Learned: UNION dedupes the full row, so same player_id with different names survives — GROUP BY player_id with MAX(name) fixes it. LEFT JOIN keeps all fact rows, NULL on no match, so orphan checks need NULL guards on the fact side. DISTINCT hides duplicates instead of letting the PK catch them. pytest only runs test_ functions; python file.py just defines them.
Struggled: DDIA Ch 2 is dense, diagnostic was too easy — next set needs to be harder. Consistency still the main risk.
Confidence: 4/5. Next: DDIA Ch 2 in parts, README + diagram, Week 2/3 review.