import duckdb

# # best game by yard - get yards per game for each team

# con = duckdb.connect("nfl.duckdb")
# con.sql(""" 
#     with game_totals as (
#         select posteam, game_id, sum(yards_gained) as game_yards
#         from plays
#         where play_type in ('pass', 'run')
#         group by posteam, game_id
#     ),
#     ordered_totals as (
#         select posteam, game_id, game_yards, rank() over (partition by posteam order by game_yards desc) as game_rnk
#         from game_totals
#         order by game_yards desc
#     )
#     select posteam, game_id, game_yards
#     from ordered_totals
#     where game_rnk = 1
# """).show()

# def get_team_yards(team: str) -> int:
#     con = duckdb.connect("nfl.duckdb")
#     team_yards = con.sql("""
#         select sum(yards_gained) 
#         from plays
#         where posteam = ? and play_type in ('run', 'pass')
#         group by posteam
#     """,
#         params = [team]).fetchall()[0][0]

#     return team_yards

# print(get_team_yards("BUF"))


con = duckdb.connect("nfl.duckdb")
# rows = con.sql("""
#     SELECT column_name, data_type
#     FROM information_schema.columns
#     WHERE table_name = 'plays'
#     AND column_name IN ('game_id', 'old_game_id', 'home_team', 'away_team', 'season', 'season_type', 'week', 'div_game')
#     ORDER BY column_name;
# """).show()

con.sql("""SELECT * FROM plays LIMIT 5""").show()