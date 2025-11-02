import operations as op
from player_stats import PlayerAttributes
import random

class Player():

    positions = {'LW': 4, 'C': 4, 'RW': 4, 'LD': 3, 'RD': 3, 'G': 2}

    def __init__(self):
        
        self.team = None
        self.number = self.set_number()
        self.first_name = self.set_first_name()
        self.last_name = self.set_last_name()
        self.position = self.set_position()
        self.handedness = random.choice(['Right', 'Left'])
        self.attributes = PlayerAttributes()

    def set_team(self, team_name):
        self.team = team_name
    
    def set_number(self):
        number = random.randint(1,99)
        return number
    
    def set_first_name(self):
        with open('first_names.txt') as f:
            fname_lines = f.readlines()
        
        first_name = fname_lines[random.randint(1, 50) - 1].strip()
        return first_name

    def set_last_name(self):
        with open('last_names.txt') as l:
            lname_lines = l.readlines()

        last_name = lname_lines[random.randint(1,50) - 1].strip()
        return last_name
    
    def set_position(self):
        # positions = {'LW': 4, 'C': 4, 'RW': 4, 'LD': 3, 'RD': 3}

        position_list = ['LW', 'C', 'RW', 'LD', 'RD', 'G']
        
        pos = random.choice(position_list)

        return pos
    
    def get_player_info(self):
        team, first_name, last_name, number, position = self.team, self.first_name, self.last_name, self.number, self.position, self.handedness
    