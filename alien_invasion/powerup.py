import pygame
from pygame.sprite import Sprite
import random


class Powerup(Sprite):
  """ A power-up that drops when an alien is destroyed """
  def __init__(self, ai_settings, screen, alien, ptype = "health"):
    super().__init__()
    self.screen = screen
    self.ai_settings = ai_settings
    self.ptype = ptype

    # Load image or use simple rect 
    if self.ptype == "health":
      self.image = pygame.image.load('images/powerup_health.jpg')
    elif self.ptype == "triple":
      self.image = pygame.image.load('images/powerup_triple.jpg')

    self.rect = self.image.get_rect()

  
   
    # start at alien position
    self.rect.centerx = alien.rect.centerx
    self.rect.centery = alien.rect.centery

    self.speed = 1

  def update(self):
    """ Move the power up-down"""
    self.rect.y += self.speed

  def blitme(self):
    """ Draw the power-up """
    self.screen.blit(self.image, self.rect)

