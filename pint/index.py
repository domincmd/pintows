import pygame
import os

os.environ["SDL_VIDEO_X11_WMCLASS"] = "program"

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("pint")
clock = pygame.time.Clock()

# Load tool icons
pencil_img = pygame.image.load("/home/tony/pintows/programs/pint/pencil.png")
eraser_img = pygame.image.load("/home/tony/pintows/programs/pint/eraser.png")

pencil_button = pygame.Rect(5, 150, 40, 40)
eraser_button = pygame.Rect(50, 150, 40, 40)

# Brush size buttons
pint_btn = pygame.Rect(230, 550, 185, 40)

size_up_btn = pygame.Rect(5, 200, 40, 40)
size_down_btn = pygame.Rect(50, 200, 40, 40)

save_btn = pygame.Rect(5, 250, 85, 40)

font = pygame.font.SysFont("Press Start 2P", 20)

UI_COLORS = [
    {"color": (0, 0, 0), "pos": (5, 5, 40, 40,)},
    {"color": (100, 100, 100), "pos": (50, 5, 40, 40,)},
    {"color": (255, 255, 255), "pos": (95, 5, 40, 40,)},
    {"color": (255, 0, 0), "pos": (5, 50, 40, 40,)},
    {"color": (0, 255, 0), "pos": (50, 50, 40, 40,)},
    {"color": (0, 0, 255), "pos": (95, 50, 40, 40,)},
    {"color": (255, 255, 0), "pos": (5, 95, 40, 40,)},
    {"color": (0, 255, 255), "pos": (50, 95, 40, 40,)},
    {"color": (255, 0, 255), "pos": (95, 95, 40, 40,)},
]

# CHANGEABLE VARIABLES
brush_color = (0, 0, 0)
brush_size = 5
last_pos = None
mode = "pencil"   # pencil or eraser

canvas_rect = pygame.Rect(200, 0, 600, 600)
pygame.draw.rect(screen, (255, 255, 255), canvas_rect)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- DRAW UI ---

    #draw ui background
    pygame.draw.rect(screen, (200, 200, 200), pygame.Rect(0, 0, 200, 600))

    for button in UI_COLORS:
        pygame.draw.rect(screen, button["color"], pygame.Rect(button["pos"]))

    # Draw tool icons
    screen.blit(pencil_img, pencil_button)
    screen.blit(eraser_img, eraser_button)

    # Brush size buttons
    pygame.draw.rect(screen, (180,180,180), size_up_btn)
    pygame.draw.rect(screen, (180,180,180), size_down_btn)

    pygame.draw.rect(screen, (180,180,180), save_btn)

    pint_txt = font.render("""pint - pinta como eu pinto""", True, (0,0,0))
    plus_txt = font.render("+", True, (0,0,0))
    minus_txt = font.render("-", True, (0,0,0))
    save_txt = font.render("Save", True, (0,0,0))
    screen.blit(pint_txt, (pint_btn.x+12, pint_btn.y+10))
    screen.blit(plus_txt, (size_up_btn.x+12, size_up_btn.y+10))
    screen.blit(minus_txt, (size_down_btn.x+12, size_down_btn.y+10))
    screen.blit(save_txt, (save_btn.x+5, save_btn.y+10))

    # --- INPUT ---
    mouse_pressed = pygame.mouse.get_pressed()
    
    if mouse_pressed[0]:
        
        mouse_pos = pygame.mouse.get_pos()

        # If drawing on canvas
        if canvas_rect.collidepoint(mouse_pos):
            draw_color = brush_color if mode == "pencil" else (255,255,255)

            if last_pos is not None:
                pygame.draw.line(screen, draw_color, last_pos, mouse_pos, brush_size)
                pygame.draw.circle(screen, draw_color, last_pos, brush_size/2)
            last_pos = mouse_pos

        else:
            # Check color buttons
            for button in UI_COLORS:
                if pygame.Rect(button["pos"]).collidepoint(mouse_pos):
                    brush_color = button["color"]
                    mode = "pencil"

            # Tool buttons
            if pencil_button.collidepoint(mouse_pos):
                mode = "pencil"

            if eraser_button.collidepoint(mouse_pos):
                mode = "eraser"

            # Brush size buttons
            if size_up_btn.collidepoint(mouse_pos):
                brush_size = min(100, brush_size + 1)

            if size_down_btn.collidepoint(mouse_pos):
                brush_size = max(1, brush_size - 1)
            
            if save_btn.collidepoint(mouse_pos):
                pygame.image.save(canvas_subsurface, "/home/tony/Desktop/1.penisge       .png")
    else:
        last_pos = None

    canvas_subsurface = screen.subsurface(canvas_rect).copy()

    pygame.display.flip()
    clock.tick(60)
