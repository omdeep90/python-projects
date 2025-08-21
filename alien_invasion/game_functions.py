
import sys
from time import sleep
import pygame
from bullet import Bullet, AlienBullet
import sound_effects as se
import random
import random,time
from alien import Alien
from powerup import Powerup


last_alien_shot_time = 0  # define once at top of game_functions.py
alien_shot_cooldown = 1.0  # seconds

def check_keydown_events(event,ai_settings, screen, stats,sb, ship, aliens, bullets, alien_bullets):
  print(f"key pressed: {event.key}")
  if event.key == pygame.K_RIGHT:
    print("Moving right")
    ship.moving_right = True
  elif event.key == pygame.K_LEFT:
    print("Moving left")
    ship.moving_left = True
  elif event.key == pygame.K_SPACE:
    se.bullet_sound.play()
    if ship.triple:
      # fire 3 bullets
      for offset in [-20, 0, 20]:
        new_bullet = Bullet(ai_settings, screen, ship)
        new_bullet.rect.x += offset
        bullets.add(new_bullet)
      
    else:
    # create a new bullet and add it to the bullets group
      new_bullet = Bullet(ai_settings, screen, ship)
      bullets.add(new_bullet)

  # Add play option
  elif event.key == pygame.K_p and not stats.game_active:
    se.play_sound.play()
    print("Starting the game")
    start_game(ai_settings, screen, stats, sb, ship, aliens, bullets, alien_bullets)


  # Add quit option
  elif event.key == pygame.K_q:
    print("Quitting game")
    sys.exit()


def check_keyup_events( event, ship):
  print(f"Key released: {event.key}")
  if event.key == pygame.K_RIGHT:
    print("Stopped moving right")
    ship.moving_right = False
  elif event.key == pygame.K_LEFT:
    print("Stopped moving left")
    ship.moving_left = False


def check_events(ai_settings, screen,stats, sb, play_button, ship, aliens, bullets, alien_bullets):
  """ Respond to keypresses and more events """
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      print("Window closed")
      sys.exit()


    elif event.type == pygame.KEYDOWN:
      check_keydown_events(event, ai_settings, screen,stats, sb, ship,aliens, bullets, alien_bullets)
      
    elif event.type == pygame.KEYUP:
      check_keyup_events(event,ship)


    elif event.type == pygame.MOUSEBUTTONDOWN:
      mouse_x, mouse_y = pygame.mouse.get_pos()
      check_play_button(ai_settings, screen, stats,sb, play_button, ship,aliens,bullets,alien_bullets, mouse_x, mouse_y)


def check_play_button(ai_settings, screen, stats,sb, play_button,ship, aliens, bullets,alien_bullets, mouse_x, mouse_y):
  """ Start a new game when the player clicks play """
  button_clicked = play_button.rect.collidepoint(mouse_x, mouse_y)
  if button_clicked and not stats.game_active:
    start_game(ai_settings, screen, stats, sb, ship, aliens, bullets, alien_bullets)


    # Reset the game settings
    ai_settings.initialize_dynamic_settings()


    # Hide the mouse cursor
    pygame.mouse.set_visible(False)


    # reset the game statistics
    stats.reset_stats()
    stats.game_active = True


    # Reset the scoreboard images
    sb.prep_score()
    sb.prep_high_score()
    sb.prep_level()
    sb.prep_ships()


    # empty the list of aliens and bullets
    aliens.empty()
    bullets.empty()


    # create a new fleet and center the ship
    create_fleet(ai_settings, screen, ship, aliens)
    ship.center_ship()


def get_number_aliens_x(ai_settings, alien_width):
  """ Determine the number of aliens that fit in a row """
  available_space_x = ai_settings.screen_width - 2 * alien_width   
  number_aliens_x = int(available_space_x/(2*alien_width))
  return number_aliens_x


def get_number_rows(ai_settings, ship_height, alien_height):
  """ Determine the number of rows of alien that fit on the screen"""
  available_space_y = (ai_settings.screen_height - (3*alien_height) - ship_height)
  number_rows = int(available_space_y /(2* alien_height))
  return number_rows


def create_alien(ai_settings, screen, aliens, alien_number, row_number):
  """ Create an alien and place it in the row """
  alien = Alien(ai_settings, screen)
  alien_width = alien.rect.width
  alien.x = alien_width + 2 * alien_width * alien_number
  alien.rect.x = alien.x
  alien.rect.y = alien.rect.height + 2* alien.rect.height * row_number
  aliens.add(alien)


def create_fleet(ai_settings, screen, ship, aliens):
  """ Create a full fleet of aliens """
  # create an alien and find the number of aliens in a row 
  alien = Alien(ai_settings, screen) 
  number_aliens_x = get_number_aliens_x(ai_settings, alien.rect.width)
  number_rows = get_number_rows(ai_settings, ship.rect.height, alien.rect.height)
  
  # Create the fleet of aliens


  for row_number in range(number_rows):
    for alien_number in range(number_aliens_x):
      create_alien(ai_settings, screen, aliens, alien_number, row_number)


def update_screen(ai_settings, screen,stats,sb, ship, aliens, bullets,alien_bullets,powerups, play_button):
  """ Update images on the screen and flip to the new screen. """
  screen.fill(ai_settings.bg_color)
  
  # Redraw all bullets behind ship and aliens
  for bullet in bullets.sprites():
    bullet.draw_bullet()


  for bullet in alien_bullets.sprites():
    bullet.draw_bullet()

  for powerup in powerups.sprites():
    powerup.blitme()
    
  ship.blitme()
  aliens.draw(screen)


  # Draw the score information 
  sb.show_score()

  # Draw remaining lives (ships left)
  sb.show_ships()

  # Draw the play button if the game is inactive
  if not stats.game_active:
    play_button.draw_button()
  pygame.display.flip()


def check_fleet_edges(ai_settings, aliens):
  """ Respond appropriately if any aliens have reached an edge """
  for alien in aliens.sprites():
    if alien.check_edges():
      change_fleet_direction(ai_settings, aliens)
      break


def change_fleet_direction(ai_settings, aliens):
  """ Drop the entire fleet and change the fleet direction """
  for alien in aliens.sprites():
    alien.rect.y += ai_settings.fleet_drop_speed
  ai_settings.fleet_direction *= -1


def update_bullets(ai_settings, screen , stats, sb, ship, aliens, bullets, powerups):
  """ Update position of bullets and get rid of old bullets """
  bullets.update()
  
   # Remove bullets that have gone off the screen
  for bullet in bullets.copy():
      if bullet.is_off_screen():
        bullets.remove(bullet)
  check_bullet_alien_collisions(ai_settings, screen, stats, sb, ship, aliens, bullets, powerups)   


def check_bullet_alien_collisions(ai_settings, screen, stats, sb, ship, aliens, bullets, powerups):
  """ Respond to bullets and aliens that have collided """
  # check for any bullets that have hit aliens
  # if so, get rid of bullet and the alien


  collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
  if collisions:
    se.alien_hit_sound.play()
    for aliens in collisions.values():
      stats.score += ai_settings.alien_points * len(aliens)
      sb.prep_score()

      # Random chance to drop a powerup
      if random.randint(1,5) == 1 and len(powerups) == 0:
        ptype = random.choice(["health", "triple"])
        powerup = Powerup(ai_settings, screen, aliens[0], ptype)
        powerups.add(powerup)

    check_high_score(stats, sb)


    
  if len(aliens) == 0:
    
    # Destroy existing bullets, speed up game and create new fleet
    # If the entire fleet is destroyed , start a new level
    bullets.empty()
    ai_settings.increase_speed()


    # Increase level
    stats.level += 1
    se.level_up_sound.play()
    sb.prep_level()


    create_fleet(ai_settings, screen, ship, aliens)


def ship_hit(ai_settings, stats, screen, sb, ship, aliens, bullets):
  se.ship_lose_sound.play()  # play hit sound


    # Reduce health if hit by alien bullet (assumed)
  ship.health_remaining -= 25  # example damage value


  if ship.health_remaining <= 0:
    # lose a life
    stats.ships_left -= 1


    sb.prep_ships()  # update scoreboard lives display


    # Reset health to full
    ship.health_remaining = ship.health_start


    # Clear aliens and bullets, create new fleet and reset ship
    aliens.empty()
    bullets.empty()
    create_fleet(ai_settings, screen, ship, aliens)
    ship.center_ship()


    # Pause to show damage
    sleep(0.5)


    if stats.ships_left <= 0:
      stats.game_active = False
      se.game_over_sound.play()
      pygame.mouse.set_visible(True)



def check_aliens_bottom(ai_settings, stats, screen,sb, ship, aliens, bullets):
  """ Check if any aliens have reached the bottom of the screen """
  screen_rect = screen.get_rect()
  for alien in aliens.sprites():
    if alien.rect.bottom >= screen_rect.bottom:
      # Treat this the same as if the ship got hit
      ship_hit(ai_settings, stats, screen,sb, ship, aliens, bullets)
      break


def update_aliens(ai_settings, screen,stats,sb, ship, aliens, bullets):
  """ Check if the fleet is at an edge and then update the position of all aliens in the fleet """
  check_fleet_edges(ai_settings, aliens)
  aliens.update()


  # look for alien-ship collision
  if pygame.sprite.spritecollideany(ship, aliens):
    ship_hit(ai_settings, stats, screen,sb, ship, aliens, bullets)
    print("ship hit!")
  # look for aliens hitting the bottom of the screen
  check_aliens_bottom(ai_settings, stats, screen,sb, ship, aliens, bullets)


def check_high_score(stats, sb):
  """ Check to see if there a new high score """
  if stats.score > stats.high_score:
    stats.high_score = stats.score
    stats.save_high_score()
    sb.prep_high_score()
 
def alien_shoot(ai_settings, screen, aliens, alien_bullets):
    global last_alien_shot_time
    current_time = time.time()

    if current_time - last_alien_shot_time > alien_shot_cooldown and aliens:
        # pick one random alien from the group
        alien = random.choice(aliens.sprites())
        bullet = AlienBullet(ai_settings, screen, alien)
        alien_bullets.add(bullet)
        last_alien_shot_time = current_time


def update_alien_bullets(ai_settings, screen, stats, sb, ship, aliens, alien_bullets):
  alien_bullets.update()

  # Remove off-screen bullets
  for bullet in alien_bullets.copy():
    if bullet.is_off_screen():
      alien_bullets.remove(bullet)


    # Check for bullet-ship collisions
  collisions = pygame.sprite.spritecollide(ship, alien_bullets, True)
  if collisions:
    ship_hit(ai_settings, stats,screen, sb, ship, aliens, alien_bullets)


def start_game(ai_settings, screen, stats, sb, ship, aliens, bullets, alien_bullets):
    # Reset the game settings
    ai_settings.initialize_dynamic_settings()

    # Reset the game statistics
    stats.reset_stats()
    stats.game_active = True

    # Reset the scoreboard
    sb.prep_score()
    sb.prep_high_score()
    sb.prep_level()
    sb.prep_ships()

    # Empty the list of aliens and bullets
    aliens.empty()
    bullets.empty()
    alien_bullets.empty()

    # Create a new fleet and center the ship
    create_fleet(ai_settings, screen, ship, aliens)
    ship.center_ship()

    # Hide the mouse cursor
    pygame.mouse.set_visible(False)

def update_powerups(ai_settings, screen, stats, ship, powerups):
  """ Update powerups and check for sjip collisions """
  powerups.update()

  # Checks if ship pick a powerup
  powerup_hit = pygame.sprite.spritecollideany(ship,powerups)
  if powerup_hit:
    if powerup_hit.ptype == "health":
      ship.health_remaining = min(ship.health_remaining + 25, ship.health_start)
    
    elif powerup_hit.ptype == "triple":
      ship.triple = True
      ship.triple_end_time = pygame.time.get_ticks() + 5000

    powerups.remove(powerup_hit)
  
  if ship.triple and pygame.time.get_ticks() > ship.triple_end_time:
    ship.triple = False