import pygame
import random


def main():
    # INITIALIZE
    pygame.init()
    pygame.font.init()
    pygame.mixer.init()
    pygame.display.set_caption("Mini Fish Game")

    resolution = (480, 270)
    
    screen = pygame.display.set_mode(resolution) # Returns a surface
    pond_surface = pygame.Surface((resolution[0]//1.7, resolution[1]//1.5))
    pond_rect = pond_surface.get_rect(center=(resolution[0]//2 + 40, resolution[1]//2))

    player_sprite = pygame.image.load("Visuals/fisherplayer.png").convert_alpha()
    player_sprite = pygame.transform.scale(player_sprite, (100,100))
    rod_tip = (105, 110)

    font = pygame.font.SysFont("Segoe UI Emoji", 25)
    small_font = pygame.font.SysFont("Arial", 15)
    biting_font = pygame.font.Font(None, 40)
    sounds = load_sounds()

    # GAME LOOP
    running = True 
    game_state = "IDLE"
    fishing_data = {
             "pond_rect": pond_rect,
             "start_time": None, 
             "wait_time": None,
             "score": 0,
             "bobber_pos": None
    }
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            else:
                game_state = handle_input(game_state, event, fishing_data, sounds)
        
        # Mechanics    
        if game_state == "WAITING":
            if random_timer(fishing_data):
                print("fish bit!")
                sounds["bite_sound"].play()
                game_state = "BITING"

                fishing_data["start_time"] = pygame.time.get_ticks()
                fishing_data["wait_time"] = 2000
        elif game_state == "BITING":
             if random_timer(fishing_data):
                print("lost fish :( back to idle!")
                sounds["cancel_sound"].play()
                game_state = "IDLE"

                fishing_data["start_time"] = pygame.time.get_ticks()
                fishing_data["wait_time"] = random.randint(1000, 7000)
        elif game_state == "CATCH":
            fishing_data["score"] += 1
            print(f"Fish caught: {fishing_data["score"]}")
            sounds["catch_sound"].play()
            game_state = "IDLE"

        # GRAPHICS
        # Colors
        green = pygame.Color(31, 250, 173)
        dark_green = pygame.Color(14, 89, 63)
        cyan = pygame.Color(123, 251, 255)
        red = pygame.Color(255, 65, 105)
        white = pygame.Color(255,255,255)

        # Basic scene
        screen.fill(green)
        pond_surface.fill(cyan)

        # Text
        score_text = font.render(f"🐟x {fishing_data['score']}", True, dark_green)
        tutorial_text = small_font.render("Click anywhere in the pond to cast :D!", True, dark_green)
        biting_text = biting_font.render("!", True, red)

        # Inserting graphics in screen
        screen.blit(pond_surface, pond_rect) # i love you rect...
        screen.blit(score_text, (10,10))
        screen.blit(player_sprite, (20, 85))
        screen.blit(tutorial_text, (185, 230))

        if game_state == "WAITING" or game_state == "BITING":
            pygame.draw.circle(screen, red, fishing_data["bobber_pos"], 7)
            pygame.draw.line(screen, white, rod_tip, fishing_data["bobber_pos"], 2)
        if game_state == "BITING":
            screen.blit(biting_text, (63, 70))

        pygame.display.flip()

    # SHUT DOWN
    pygame.quit()


def handle_input(game_state, event, fishing_data, sounds):
    if game_state == "IDLE":
        if event.type == pygame.MOUSEBUTTONDOWN:
            if is_valid_click(event, fishing_data["pond_rect"]):
                print("pond clicked!")
                fishing_data["bobber_pos"] = event.pos 
                sounds["splash_sound"].play()
                game_state = "WAITING"

                fishing_data["start_time"] = pygame.time.get_ticks()
                fishing_data["wait_time"] = random.randint(1000, 7000)
    elif game_state == "WAITING":
        if event.type == pygame.MOUSEBUTTONDOWN:
            if is_valid_click(event, fishing_data["pond_rect"]):
                print("return to idle!")
                sounds["cancel_sound"].play()
                game_state = "IDLE"
    elif game_state == "BITING":
        if event.type == pygame.MOUSEBUTTONDOWN:
            if is_valid_click(event, fishing_data["pond_rect"]):
                print("fish caugth :D!")
                game_state = "CATCH"

    return game_state


def random_timer(fishing_data):
    current_time = pygame.time.get_ticks()
    elapsed_time = current_time - fishing_data["start_time"]
    if elapsed_time >= fishing_data["wait_time"]:
         return True 
    return False


def is_valid_click(event, rect):
    if event.button == 1:
        if rect.collidepoint(event.pos):
            return True
    return False


def load_sounds():
    # just bc main is getting way too long
    sounds = {
        "splash_sound": pygame.mixer.Sound("Sound_effects/splash.wav"),
        "bite_sound": pygame.mixer.Sound("Sound_effects/bite.wav"),
        "cancel_sound": pygame.mixer.Sound("Sound_effects/cancel.wav"),
        "catch_sound": pygame.mixer.Sound("Sound_effects/catch.wav"),
    } 
    # actually a dictionary is much better for this lol
    return sounds


if __name__ == "__main__":
    main()