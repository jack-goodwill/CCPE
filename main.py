import json

with open('1297668.json', 'r') as file:
    data = json.load(file)


inn1 = 0
inn2 = 0
inn3 = 0

players = {}



for inning in data["innings"]:
    for over in inning["overs"]:
        for delivery in over["deliveries"]:
            batter = delivery["batter"]
            runs = delivery["runs"]["batter"]

            if batter not in players:
                players[batter] = {
                    "runs" : 0,
                    "balls" : 0,
                    "average" : 0,
                    "fours" : 0,
                    "sixes" : 0,
                    "strike_rate" : 0,
                    "boundary_percentage" : 0,
                    "times_out" : 0
                }

            for wicket in delivery.get("wickets", []):
                player_out = wicket["player_out"]
                # Ensure player_out has a stats entry if they haven't batted yet.
                players.setdefault(player_out, {
                    "runs": 0, "balls": 0, "fours": 0, "sixes": 0,
                    "strike_rate": 0, "boundary_percentage": 0, "times_out": 0,
                    })
                players[player_out]["times_out"] += 1

            players[batter]["runs"] += runs
            players[batter]["balls"] += 1
            if runs == 4:   
                players[batter]["fours"] += 1
            if runs == 6:
                players[batter]["sixes"] += 1








for player in players:
    runs = players[player]["runs"]
    ball = players[player]["balls"]
    times_out = players[player]["times_out"]    

    if ball > 0:
        players[player]["strike_rate"] = round(runs/ball * 100, 2)
    
    boundary_runs = (players[player]["fours"] * 4) + (players[player]["sixes"] * 6)
    
    if players[player]["runs"] > 0:
        players[player]["boundary_percentage"] = round((boundary_runs / players[player]["runs"]) * 100, 2)

    if times_out > 0:
        players[player]["average"] = runs/times_out
    else:
        players[player]["average"] = runs


    






print("Player Statistics:",players)
