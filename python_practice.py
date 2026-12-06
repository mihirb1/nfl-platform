import duckdb

class Team:
    # yards maps this team's oppponents to the number of yards they got in total
    def __init__(self, name: str):
        self.name = name
        self.yards = {}

    def add_game(self, opponent: str, yards: int) -> None:
        self.yards[opponent] = self.yards.get(opponent, 0) + yards


    def total(self) -> int:
        total_yards = 0
        for yards in self.yards.values():
            total_yards += yards

        return total_yards

# make a BUF object, and for each opponent played, add that game and yards to add_game

buffalo_bills = Team("BUF")

con = duckdb.connect("nfl.duckdb")
team_yards = con.sql("""
    select defteam, sum(yards_gained) as total_yards
    from plays
    where posteam = ? and play_type in ('run', 'pass')
    group by defteam
""", params = ["BUF"]).fetchall()

for opponent, game_yards in team_yards:
    buffalo_bills.add_game(opponent, game_yards)

print(buffalo_bills.yards)
print(buffalo_bills.total())