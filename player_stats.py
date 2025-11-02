import random

class PlayerAttributes():

    def __init__(self):
        self.skating_speed = 0
        self.set_rand_skating_speed()
        self.shot_accuracy = 0
        self.set_rand_shot_accuracy()
        self.shot_speed = 0
        self.set_rand_shot_speed()
        # self.goal_chance = float(random.randint(0, 5) + (.01 * random.randint(0, 9)))

    def set_rand_skating_speed(self):
        self.skating_speed = random.randint(70, 97) 

    def set_skating_speed(self, speed=0):
        self.skating_speed = speed
    
    def get_skating_speed(self):
        return self.skating_speed
    
    def set_rand_shot_accuracy(self):
        self.shot_accuracy = random.randint(70, 97)

    def set_shot_accuracy(self, acc):
        self.shot_accuracy = acc

    def get_shot_accuracy(self):
        return self.shot_accuracy
    
    def set_rand_shot_speed(self):
        self.shot_speed = random.randint(70, 97)
    
    def set_shot_speed(self, speed):
        self.shot_speed = speed

    def get_shot_speed(self):
        return self.shot_speed
    
    def get_player_attributes(self):
        return f'Skating speed @ {self.get_skating_speed()} || Shot accuracy @ {self.get_shot_accuracy()} || Shot speed @ {self.get_shot_speed()}'
        
    
p = PlayerAttributes()

print(p.get_player_attributes())