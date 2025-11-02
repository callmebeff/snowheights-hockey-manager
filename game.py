import player_info as pl
import team_info as ht
import operations as op
import random

def generate_team_name():

    with open('teams.txt') as t:
        tname_lines = t.readlines()

    team_name = tname_lines[random.randint(1, 17)-1].strip()
    return team_name

# with open('teams.txt') as iterator_for_teams:
#     tname_lines = iterator_for_teams.readlines()
    
#     for n in tname_lines:
#         if tname_lines.index(n) == len(tname_lines)-1:
#             pass
#         else:
#             tname_lines.index(n)
#             tname_lines[tname_lines.index(n)]= n.replace(n, n[:-1])

def gen_team():

    t = ht.HockeyTeam(generate_team_name())
    print(t.team_name)

    return t

def fill_roster(t):

    print(t.team_name)
    while t.get_remaining_roster_spots() > 0:
        t.add_roster_player(pl.Player())

    # t.print_roster()
    # t.print_roster_counts()

def get_team_name():
    t = gen_team()
    name = str(t.team_name)
    return name

# player_skating_speeds, player_shot_accuracy, player_shot_speeds = 0, 0, 0


# for player in t.roster():
#     print(f'{player.last_name}, {player.position} -> {player.attributes.get_player_attributes()}')
#     player_skating_speeds += player.attributes.get_skating_speed()
#     player_shot_accuracy += player.attributes.get_shot_accuracy()
#     player_shot_speeds += player.attributes.get_shot_speed()



# avg_skating_speeds = player_skating_speeds / 20
# avg_shot_accuracy = player_shot_accuracy / 20
# avg_shot_speed = player_shot_speeds / 20



# print('TEAM STATISTICS (AVERAGES)\n',
#       'Average skating speed: ', avg_skating_speeds, '\n',
#       'Average shot accuracy: ', avg_shot_accuracy, '\n',
#       'Average shot speed: ', avg_shot_speed, '\n')

