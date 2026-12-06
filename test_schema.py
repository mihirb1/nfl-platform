import duckdb


def test_fact_plays_count():
    con = duckdb.connect("nfl.duckdb")
    n = con.sql("SELECT COUNT(*) FROM fact_plays").fetchall()[0][0]

    assert n == 48771

def test_primary_key_uniqueness():
    con = duckdb.connect("nfl.duckdb")
    total_rows = con.sql("SELECT COUNT(*) FROM fact_plays").fetchall()[0][0]
    unique_rows = con.sql(
        """
            WITH distinct_rows AS (
                SELECT DISTINCT game_id, play_id
                FROM fact_plays
            )
            SELECT COUNT(*) 
            FROM distinct_rows;
        """).fetchall()[0][0]

    assert total_rows == unique_rows

def test_no_orphan_rows():
    con = duckdb.connect("nfl.duckdb")
    mismatched_rows = con.sql("""
    select count(*)
    from fact_plays f
    left join dim_game g on f.game_id = g.game_id
    left join dim_team t1 on f.posteam = t1.team_id
    left join dim_team t2 on f.defteam = t2.team_id
    left join dim_player p1 on f.passer_player_id = p1.player_id
    left join dim_player p2 on f.rusher_player_id = p2.player_id
    left join dim_player p3 on f.receiver_player_id = p3.player_id
    where 
        (f.game_id is not null and g.game_id is null) or 
        (f.posteam is not null and t1.team_id is null) or 
        (f.defteam is not null and t2.team_id is null) or 
        (f.passer_player_id is not null and p1.player_id is null) or 
        (f.rusher_player_id is not null and p2.player_id is null) or 
        (f.receiver_player_id is not null and p3.player_id is null)

    """).fetchall()[0][0];

    assert mismatched_rows == 0

def test_dim_game_count():
    con = duckdb.connect("nfl.duckdb")
    total_games = con.sql("select count(*) from dim_game").fetchall()[0][0]

    assert total_games == 285

def test_dim_player_count():
    con = duckdb.connect("nfl.duckdb")
    total_players = con.sql("select count(*) from dim_player").fetchall()[0][0]

    assert total_players == 611

def test_dim_team_count():
    con = duckdb.connect("nfl.duckdb")
    total_teams = con.sql("select count(*) from dim_team").fetchall()[0][0]

    assert total_teams == 32