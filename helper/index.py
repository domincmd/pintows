import pygame
import os
import sys

# IMPORTANT: let the compositor draw the transparency
os.environ["SDL_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR"] = "0"
os.environ["SDL_VIDEO_X11_WMCLASS"] = "desktop_helper"

pygame.init()

# Note the SRCALPHA + NOFRAME
screen = pygame.display.set_mode((212, 292), pygame.NOFRAME | pygame.SRCALPHA)

helper = pygame.image.load("vindiesel.png").convert_alpha()
helper = pygame.transform.scale_by(helper, 4)

clock = pygame.time.Clock()

while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Fully clear window (alpha = 0)
    screen.fill((0, 0, 0, 0))

    # Draw your sprite
    screen.blit(helper, (0, 0))

    pygame.display.update()
    clock.tick(60)
