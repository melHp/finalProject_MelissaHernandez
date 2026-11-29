import pygame


def main():
    # INITIALIZE
    pygame.init()
    pygame.display.set_caption("Mini Fish Game")

    resolution = (480, 270)
    
    screen = pygame.display.set_mode(resolution) # Returns a surface
    pond_surface = pygame.Surface((resolution[0]//1.7, resolution[1]//1.5))
    pond_rect = pond_surface.get_rect(center=(resolution[0]//2, resolution[1]//2))

    # GAME LOOP
    running = True 
    game_state = "IDLE"
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if game_state == "IDLE" and event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: # this means left click
                    if pond_rect.collidepoint(event.pos):
                        print("pond clicked!") 
                        game_state = "WAITING" 
            elif game_state == "WAITING":
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1: 
                        if pond_rect.collidepoint(event.pos):
                            print("return to idle!")
                            game_state == "IDLE"
            elif game_state == "BITING":
                pass
            elif game_state == "CATCH":
                pass

        if game_state == "IDLE":
            # return to no line casted
            pass
        elif game_state == "WAITING":
            # function that randomizes waiting
            pass
    
        # Graphics
        green = pygame.Color(31, 250, 173)
        screen.fill(green)

        cyan = pygame.Color(123, 251, 255)
        pond_surface.fill(cyan)

        screen.blit(pond_surface, pond_rect) # i love you rect...

        pygame.display.flip()

    # SHUT DOWN
    pygame.quit()

def waiting():
    pass 

if __name__ == "__main__":
    main()