import pygame


def main():
    # INITIALIZE
    pygame.init()
    pygame.display.set_caption("Mini Fish Game")
    resolution = (640, 360)
    screen = pygame.display.set_mode(resolution) # Returns a surface

    # GAME LOOP
    running = True 
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
    
        # Graphics
        green = pygame.Color(31, 250, 173)
        screen.fill(green)

        pond_surface = pygame.Surface((resolution[0]//2, resolution[1]//2))
        cyan = pygame.Color(123, 251, 255)
        pond_surface.fill(cyan)
        screen.blit(pond_surface, (0,0))

        pygame.display.flip()

    # SHUT DOWN
    pygame.quit()


if __name__ == "__main__":
    main()