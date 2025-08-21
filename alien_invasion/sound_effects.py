import pygame
pygame.mixer.init()

bullet_sound = pygame.mixer.Sound('alien_invasion/sound/bullet.mp3')
alien_hit_sound = pygame.mixer.Sound('alien_invasion/sound/alien-hit.mp3')
ship_lose_sound = pygame.mixer.Sound('alien_invasion/sound/ship-lose.mp3')
level_up_sound = pygame.mixer.Sound('alien_invasion/sound/level-up.mp3')
game_over_sound = pygame.mixer.Sound('alien_invasion/sound/game-over.mp3')
play_sound = pygame.mixer.Sound('alien_invasion/sound/play.mp3')