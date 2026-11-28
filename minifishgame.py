import pygame


def main():
    # INITIALIZE
    pygame.init()
    pygame.display.set_caption("Mini Fish Game")
    resolution = (640, 360)
    screen = pygame.display.set_mode(resolution) # Returns a surface

    # SHUT DOWN
    pygame.quit()


if __name__ == "__main__":
    main()