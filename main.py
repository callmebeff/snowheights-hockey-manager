
import pygame
from pygame.locals import *
import pygame_menu
from functools import partial
import game
import team_info
import player_info as pi
import pandas as pd

def gen_team(to_ret=None):

    ht = team_info.HockeyTeam()
    game.fill_roster(ht)
    return ht

def get_roster(team):
    
    return team.roster


def main():
    # Initialise screen
    pygame.init()
    screen = pygame.display.set_mode((1920, 720))
    pygame.display.set_caption('Snowheights Hockey Manager')

    ht = gen_team()
    menu_team_roster = pygame_menu.Menu(
        height=720,
        width=1920,
        onclose=pygame_menu.events.EXIT,
        title=ht.team_name,
        columns=4,
        rows=20
    )

    # Create table for team roster
    table_roster = menu_team_roster.add.table()
    table_roster.default_cell_padding = 5
    table_roster.default_row_background_color = 'white'
    bold_font = pygame_menu.font.FONT_OPEN_SANS_BOLD
    table_roster.add_row([
        'Jersey Number', 
        'First Name', 
        'Last Name', 
        'Position', 
        'Handedness', 
        'Skating Speed', 
        'Shot Accuracy', 
        'Shot Speed'], cell_font=bold_font)

    
    for player in ht.roster():
        print(player.last_name)
        table_roster.add_row([player.number, 
                              player.first_name, 
                              player.last_name, 
                              player.position, 
                              player.handedness, 
                              player.attributes.get_skating_speed(),
                              player.attributes.get_shot_accuracy(),
                              player.attributes.get_shot_speed()])



    # Add menu options
    menu = pygame_menu.Menu("Snowheights Hockey Manager", width=1920, height=720, onclose=pygame_menu.events.EXIT,rows=3,surface=screen, theme=pygame_menu.themes.THEME_BLUE)
    menu.add.button('Play', menu_team_roster)
    menu.add.button('Options', None)
    menu.add.button('Exit', pygame_menu.events.EXIT)

    # Event loop
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                return

        menu.mainloop(surface=screen)
        pygame.display.flip()
        
if __name__ == '__main__': 
    main()