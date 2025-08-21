import sys
import pygame
from pygame.sprite import Group
from settings import Settings
from game_stats import GameStats
from scoreboard import Scoreboard
from button import Button
from ship import Ship
from alien import Alien
import game_functions as gf


def run_game():

  # initialize game, settings and create a screen object
  pygame.init()
  ai_settings = Settings()
  screen = pygame.display.set_mode((ai_settings.screen_width, ai_settings.screen_height))
  pygame.display.set_caption("Alien Invasion")

  # Make the play button
  play_button = Button(ai_settings, screen, "Play")

  # Create an instance to store game statistics and create a scoreboard
  stats = GameStats(ai_settings)
  sb = Scoreboard(ai_settings, screen, stats)

  # set the background color
  bg_color = (230,230,230)

  # Make a ship for the game
  ship = Ship(ai_settings,screen, health = 100)

  # Make a group to store bullets in
  bullets = pygame.sprite.Group()

  # Create alien bullets group
  alien_bullets = pygame.sprite.Group()

  # Create a powerup
  powerups = pygame.sprite.Group()

  # Make a group of aliens
  aliens = Group()

  # create the fleet of aliens
  gf.create_fleet(ai_settings, screen, ship, aliens)

# start the main loop for the game
  while True:
    gf.check_events(ai_settings, screen,stats, sb, play_button, ship,aliens, bullets, alien_bullets)


    if stats.game_active:
       
      ship.update()
      ship.blitme()
      gf.update_bullets(ai_settings, screen, stats, sb, ship, aliens, bullets, powerups)
    
      # update aliens
      gf.update_aliens(ai_settings, screen, stats,sb, ship, aliens, bullets)

      gf.alien_shoot(ai_settings, screen, aliens, alien_bullets)


        # update alien bullets and check collisions
      gf.update_alien_bullets(ai_settings, screen, stats, sb, ship, aliens, alien_bullets)
      
      gf.update_powerups(ai_settings, screen, stats,ship, powerups)

    gf.update_screen(ai_settings, screen, stats,sb, ship, aliens, bullets, alien_bullets,powerups, play_button)
    
run_game()  