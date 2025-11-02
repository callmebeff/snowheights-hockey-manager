import player_info as pl
import random

class HockeyTeam():


    def __init__(self, team_name=None):
        if team_name == None:
            self.team_name = self.generate_team_name()
        elif team_name != None:
            self.team_name = team_name
        
        self.roster_size_total = 20
        self.remaining_roster_spots = 20
        self.left_wingers = [] 
        self.centers = [] 
        self.right_wingers = [] 
        self.left_defensemen = [] 
        self.right_defensemen = [] 
        self.goalies = [] 


    def generate_team_name(self):

        with open('teams.txt') as t:
            tname_lines = t.readlines()

        team_name = tname_lines[random.randint(1, 17)-1].strip()
        return team_name
    
    def update_roster_size(self):

        self.remaining_roster_spots = 20 - (len(self.left_wingers) + len(self.centers) + len(self.right_wingers) + len(self.left_defensemen) + len(self.right_defensemen) + len(self.goalies))


    def get_remaining_roster_spots(self):

        return self.remaining_roster_spots
    

    def add_roster_player(self, n):
    
        
        if n.position == 'LW' and len(self.left_wingers) < 4:
            self.left_wingers.append(n)
            n.set_team(self.team_name)

        elif n.position == 'C' and len(self.centers) < 4:
            self.centers.append(n)
            n.set_team(self.team_name)

        elif n.position == 'RW' and len(self.right_wingers) < 4:

            self.right_wingers.append(n)
            n.set_team(self.team_name)

        elif n.position == 'LD' and len(self.left_defensemen) < 3:

            self.left_defensemen.append(n)
            n.set_team(self.team_name)

        elif n.position == 'RD'and len(self.right_defensemen) < 3:

            self.right_defensemen.append(n)
            n.set_team(self.team_name)

        elif n.position == 'G'and len(self.goalies) < 2:
            self.goalies.append(n)
            n.set_team(self.team_name)

        else:
            pass
            # team_roster = self.roster()

            # for player in team_roster:
            #     print(f'{player.first_name} {player.last_name} | {player.number} | {player.position} | {player.team}')
            # raise('Issue adding roster player -- likely exceeded count')
        

        self.update_roster_size()

    def roster(self):
        
        team_roster = self.left_wingers + self.centers + self.right_wingers + self.left_defensemen + self.right_defensemen + self.goalies

        # team_roster = f'               {self.team_name}   \n\
        #     {self.left_wingers}\n\
        #     {self.centers}\n\
        #     {self.right_wingers}\n\
        #     {self.left_defensemen}\n\
        #     {self.right_defensemen}\n\
        #     {self.goalies}'
        
        return team_roster
    
    def print_roster(self):
        # team_roster = f'\n\
        # {self.team_name}   \n\
        # {self.left_wingers}\n\
        # {self.centers}\n\
        # {self.right_wingers}\n\
        # {self.left_defensemen}\n\
        # {self.right_defensemen}\n\
        # {self.goalies}'
        for player in self.roster():
            print(f'{player.first_name} {player.last_name} | {player.number} | {player.position} | {player.handedness} | {player.team}')

    def print_roster_counts(self):
        print(f'LW: {len(self.left_wingers)},\
        C: {len(self.centers)},\
        RW: {len(self.right_wingers)},\
        LD: {len(self.left_defensemen)},\
        RD: {len(self.right_defensemen)},\
        G: {len(self.goalies)}')

