import os
import csv

# count all points from saved games
def get_all_players_stats(old_player_stats = None):
    # check if passed name is player with most points
    def get_max_current_points_name(name, current_points):
        start = current_points[name]
        for i in range(len(current_points)):
            if current_points[i] > start and i != name:
                return False
        return True
    
    if old_player_stats == None:
        all_players = []
        points_stats = []
        games_stats = []
        plays_stats = []
        plays_won = []
        games_won = []
    
    else:
        old_player_stats = list(zip(*old_player_stats))
        all_players = list(old_player_stats[0])
        points_stats = list(old_player_stats[1])
        games_stats = list(old_player_stats[2])
        plays_stats = list(old_player_stats[4])
        plays_won = list(old_player_stats[5])
        games_won = list(old_player_stats[3])
    
    names = []
    rowes = []
    temp = False

    # get all existing files
    files = os.listdir("saved_games")
    temp_files = os.listdir("temporary_files")
    if len(temp_files) > 0:
        files = files + temp_files
        temp = True
    
    games_sum = 0
    plays_sum = 0

    # counting points in every game
    for i in files:

        rowes.clear()
        names.clear()

        if temp == True and i in temp_files:
            folder = "temporary_files"
        else:
            folder = "saved_games"
        print(folder, i)

        # reading data from csv files
        with open(os.path.join(folder, i), "r") as f:
            csvreader = csv.reader(f, delimiter= "\n")
            for row in csvreader:
                rowes.append(row)
            names = rowes[0][0].split(",")
            current_points = rowes[-1][0].split(",")[1:]
            summary_stats = []
            help_stats = rowes[2:]

            # converting csv to points list
            for i in help_stats:
                points = i[0].split(",")[1:]
                points = [int(x) for x in points]
                summary_stats.append(points)

        # append lists with current data 
        for name in names:

            # get number of player in current game
            player = names.index(name)

            # add to lists if no counted game with this player
            if name not in all_players:
                all_players.append(name[0].upper() + name[1:])
                points_stats.append(int(current_points[player]))
                games_stats.append(1)
                plays_stats.append(len(rowes)-3)
                
                if get_max_current_points_name(player, current_points):
                    games_won.append(1)
                else: 
                    games_won.append(0)
                
                plays_won.append(0)
                for play in range(len(summary_stats) - 1):
                    if summary_stats[play][player] < summary_stats[play + 1][player]:
                        plays_won[all_players.index(name)] += 1
                print(all_players)
                print(points_stats)
                print(games_stats)
                print(plays_stats)
                print(games_won)
                print(plays_won)
                print(len(all_players), len(points_stats), len(games_stats), len(plays_stats), len(games_won), len(plays_won))

            # updating lists if already in
            else: 
                player_from_all = all_players.index(name)
                print(player_from_all)
                print(points_stats)
                points_stats[player_from_all] += int(current_points[player])
                games_stats[player_from_all] += 1
                plays_stats[player_from_all] += len(rowes)-3

                if get_max_current_points_name(player, current_points):
                    games_won[player_from_all] += 1

                for play in range(len(summary_stats) - 1):
                    if summary_stats[play][player] < summary_stats[play + 1][player]:
                        plays_won[player_from_all] += 1
                print(all_players)
                print(points_stats)
                print(games_stats)
                print(plays_stats)
                print(games_won)
                print(plays_won)
                print(len(all_players), len(points_stats), len(games_stats), len(plays_stats), len(games_won), len(plays_won))

        games_sum = len(files)
        plays_sum = sum(plays_won)

    zipped_list = list(zip(all_players, points_stats, games_stats, games_won, plays_stats, plays_won))
    sorted_list = sorted(zipped_list, key = lambda x: x[1], reverse = True)

    return sorted_list, games_sum, plays_sum