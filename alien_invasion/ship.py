import pygame
from pygame.sprite import Sprite

# define colors
red = (255, 0, 0)
green = (0, 255, 0)

class Ship(Sprite):
  def __init__(self, ai_settings ,screen, health = 100):
    """Initialize the ship and set its starting position"""
    super(Ship, self).__init__()
    self.screen = screen
    self.ai_settings = ai_settings

    self.max_health = 100
    self.health = self.max_health

    try:
       self.image = pygame.image.load('alien_invasion/images/ship.bmp')
       self.image = pygame.transform.scale(self.image, (64, 64))  # Scale to 64x64 pixels
    except pygame.error:
        # If image file not found, create a simple rectangle as fallback
        print("Ship image not found, using rectangle")
        self.image = pygame.Surface((64, 64))
        self.image.fill((0, 255, 0))  # Green rectangle
    
    # In your __init__ method, after loading the image:


    self.rect = self.image.get_rect()
    self.screen_rect = screen.get_rect()

    # start each new ship at the bottom center of the screen
    self.rect.centerx = self.screen_rect.centerx
    self.rect.bottom = self.screen_rect.bottom - 40

    # store a decimal value for this ship's center
    self.center = float(self.rect.centerx)

    # Movement flags
    self.moving_right = False
    self.moving_left = False
    
    # Health values
    self.health_start = health
    self.health_remaining = health

    self.triple = False
    self.triple_end_time = 0

  def center_ship(self):
    """ Center the ship on the screen """
    self.center = self.screen_rect.centerx
    self.rect.centerx = self.center

  def update(self):
    """ Update the ship's position based on the movement flags """
    # update the ship center value not the rect
    if self.moving_right and self.rect.right < self.screen_rect.right:
      self.center += self.ai_settings.ship_speed_factor
    if self.moving_left and self.rect.left > 0:
      self.center -= self.ai_settings.ship_speed_factor
    
    # update rect object from self.center
    self.rect.centerx = self.center
    
  def draw_health_bar(self):
    """ Draw health bar below the ship """
    bar_x = self.rect.x
    bar_y = self.rect.bottom + 10
    bar_width = self.rect.width
    bar_height = 15

    pygame.draw.rect(self.screen, red, (bar_x, bar_y, bar_width, bar_height))
    if self.health_remaining > 0:
      health_width = int(bar_width * (self.health_remaining / self.health_start))
      pygame.draw.rect(self.screen, green, (bar_x, bar_y, health_width, bar_height))
    
  def blitme(self):
    """Draw the ship at its current location"""
    self.screen.blit(self.image, self.rect)
    self.draw_health_bar()