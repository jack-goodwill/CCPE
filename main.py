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
                    "fours" : 0,
                    "sixes" : 0,
                    "strike_rate" : 0,
                    "boundary_percentage" : 0
                }

            players[batter]["runs"] += runs
            players[batter]["balls"] += 1
            if runs == 4:   
                players[batter]["fours"] += 1
            if runs == 6:
                players[batter]["sixes"] += 1








for player in players:
    runs = players[player]["runs"]
    ball = players[player]["balls"]

    if ball > 0:
        players[player]["strike_rate"] = round(runs/ball * 100, 2)


for player in players:
    boundary_runs = (players[player]["fours"] * 4) + (players[player]["sixes"] * 6)

    if players[player]["runs"] > 0:
        players[player]["boundary_percentage"] = round((boundary_runs / players[player]["runs"]) * 100, 2)






print("Player Statistics:",players)
