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
        screen.fill((36, 250, 176))
        pygame.display.flip()

    # SHUT DOWN
    pygame.quit()


if __name__ == "__main__":
    main()