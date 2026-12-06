markdown
# NFL Platform

NFL play-by-play analytics platform built with DuckDB and Python.
Data: nflverse 2025 season play-by-play, 48,771 plays.

## Architecture

data/play_by_play_2025.parquet
|
v
plays (48,771 rows)
|
+--> dim_team (32 teams)
+--> dim_game (285 games)
+--> dim_player (611 players)
+--> fact_plays (48,771 plays)


## Schema

- `plays` — raw play-by-play, 48,771 rows
- `dim_team` — 32 teams, PK `team_id`
- `dim_game` — 285 games, PK `game_id`
- `dim_player` — 611 players, PK `player_id`
- `fact_plays` — 48,771 plays, PK `game_id` + `play_id`

`fact_plays` references `dim_game` on `game_id`, `dim_team` on `posteam` / `defteam`, and `dim_player` on passer / rusher / receiver player ids. FK integrity checks return 0 orphans.

## How to run

```bash
python load_data.py
python build_schema.py
pytest test_schema.py -v
build_schema.py is rerunnable — running it twice gives the same tables and counts.

Tests
6 pytest tests in test_schema.py: row counts, PK uniqueness, FK integrity (0 orphans).