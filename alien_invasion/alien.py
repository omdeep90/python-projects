import pygame
from pygame.sprite import Sprite  
import settings

class Alien(Sprite):
    """ A class to represent a single alien in the fleet. """

    def __init__(self, ai_settings, screen):
        """ Initialize the alien and set its starting position """
        super(Alien, self).__init__()
        self.screen = screen
        self.ai_settings = ai_settings

        # load the alien image and set its rect attributes
        self.image = pygame.image.load('alien_invasion/images/alien.bmp')
        self.image = pygame.transform.scale(self.image, (64, 64))
        self.rect = self.image.get_rect()

        # start each new alien near the top left of the screen

        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # store the alien exact position
        self.x = float(self.rect.x)

    def check_edges(self):
        """ Return true if alien is at the edge of screen """
        screen_rect = self.screen.get_rect()
        if self.rect.right >= screen_rect.right:
            return True
        elif self.rect.left <= 0:
            return True
        
    def update(self):
        """ Move the alien right or left """
        self.x += (self.ai_settings.alien_speed_factor * self.ai_settings.fleet_direction)
        self.rect.x = self.x 

    def blitme(self):
        """Draw the alien at its current location"""
        self.screen.blit(self.image, self.rect)