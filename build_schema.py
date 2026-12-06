import duckdb

con = duckdb.connect("nfl.duckdb")
con.sql("""
    create or replace table dim_team (team_id varchar primary key);
    insert into dim_team (team_id)
        select distinct posteam
        from plays
        where posteam is not null;

    select count(*) from dim_team;
""").show()

con.sql("""
    create or replace table 
        dim_game (
            game_id varchar primary key,
            away_team varchar,
            home_team varchar,
            div_game integer,
            old_game_id varchar,
            season integer,
            season_type varchar,
            week integer
        );
    insert into dim_game (
            game_id,    
            away_team, 
            home_team, 
            div_game, 
            old_game_id, 
            season, 
            season_type, 
            week)
        select distinct 
            game_id, away_team, home_team, div_game,
            old_game_id, season, season_type, week
        from plays;

    select * from dim_game
    order by week;
""").show()

con.sql("""
    create or replace table
        dim_player (
            player_id varchar primary key,
            player_name varchar
        );
    insert into dim_player (player_id, player_name)
        select player_id, max(player_name) as player_name
        from (
            select passer_player_id as player_id, passer_player_name as player_name from plays where passer_player_id is not null
            union
            select rusher_player_id, rusher_player_name from plays where rusher_player_id is not null
            union
            select receiver_player_id, receiver_player_name from plays where receiver_player_id is not null
        )
        group by player_id;
    select player_id, player_name from dim_player;
""").show()

con.sql("""
    create or replace table
        fact_plays(
            game_id varchar, 
            play_id integer,
            posteam varchar,
            defteam varchar,
            passer_player_id varchar,
            rusher_player_id varchar,
            receiver_player_id varchar,
            yards_gained integer,
            posteam_score integer,
            defteam_score integer,
            play_type varchar,
            down integer,
            ydstogo integer,
            primary key (game_id, play_id)

        );
    insert into fact_plays
        select  
            game_id, play_id, posteam, defteam, passer_player_id, rusher_player_id, receiver_player_id, 
            yards_gained, posteam_score, defteam_score, play_type, down, ydstogo
        from plays;
    select *
    from fact_plays
    limit 10;

""").show()

con.sql("""
    select f.game_id, g.game_id, f.posteam, t1.team_id, f.defteam, t2.team_id, f.passer_player_id, p1.player_id, f.rusher_player_id, p2.player_id, f.receiver_player_id, p3.player_id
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

""").show();

con.sql("""
    select count(*) as total_plays from fact_plays;

""").show()

con.sql("""    
    select count(*) as total_games from dim_game;
""").show()

con.sql("""    
    select count(*) as total_players from dim_player;
""").show()

con.sql("""    
    select count(*) as total_teams from dim_team;
""").show()