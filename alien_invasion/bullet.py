import pygame
from pygame.sprite import Sprite

class Bullet(Sprite):
    """ A class to manage bullets fired from ship"""

    def __init__(self, ai_settings, screen, ship):
        """ Create a bullet object at the ship current position"""
        super().__init__()
        self.screen = screen

        # create a bullet rect at (0,0) and then set correct position
        self.rect = pygame.Rect(0, 0, ai_settings.bullet_width, ai_settings.bullet_height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top  # Bullet starts just above the ship

        # store the bullet position as a decimal value
        self.y = float(self.rect.y)

        self.color = ai_settings.bullet_color
        self.speed_factor = ai_settings.bullet_speed_factor

    def update(self):
        """ Move the bullet up the screen"""
        # update the decimal position of the bullet
        self.y -= self.speed_factor
        # update the rect position
        self.rect.y = self.y

    def draw_bullet(self):
        """ Draw the bullet to the screen"""
        pygame.draw.rect(self.screen, self.color, self.rect)

    def is_off_screen(self):
        """ Return True if bullet has moved off the top of screen"""
        return self.rect.bottom <= 0
    
class AlienBullet(pygame.sprite.Sprite):
    def __init__(self, ai_settings, screen, alien):
        super(AlienBullet, self).__init__()
        self.screen = screen

        # CReate bullet rect starting at alien midbottom

        self.rect = pygame.Rect(0,0,ai_settings.alien_bullet_width , ai_settings.alien_bullet_height)
        self.rect.centerx = alien.rect.centerx
        self.rect.top = alien.rect.bottom

        self.y = float(self.rect.y)
        self.color = (255, 0, 0)
        self.speed_factor = ai_settings.alien_bullet_speed

    def update(self):
        """ Move the bullet downwards """
        self.y += self.speed_factor
        self.rect.y = self.y
    
    def draw_bullet(self):
        pygame.draw.rect(self.screen, self.color, self.rect)
    
    def is_off_screen(self):
        return self.rect.top >= self.screen.get_rect().bottom