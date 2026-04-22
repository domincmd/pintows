import pygame
import os

os.environ["SDL_VIDEO_X11_WMCLASS"] = "program"

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("cock clicker")
clock = pygame.time.Clock()


#initialize variables
cocks = 0
cps = 0 #cocks per second

#initialize font
font = pygame.font.Font(None, 36)




# ---- IMAGE LOADING ----
# Load high quality original
original_cock = pygame.image.load("/home/tony/pintows/programs/cockclicker/cock.png").convert_alpha()

# Pre-scale both versions ONCE
cock_small = pygame.transform.scale(original_cock, (210, 270))
cock_big = pygame.transform.scale(original_cock, (240, 300))

# Start with small
cock = cock_small
cock_rect = cock.get_rect(topleft=(150, 150))
old_center = cock_rect.center


# ---- UI LOADING ----
ui_rect = pygame.Rect(500, 0, 300, 600)

ui_buttons = [
    [{"pos": (500, 0, 300, 50), "name": "copo de leite", "price": 5, "cps": 0.2}, "/home/tony/pintows/programs/cockclicker/items/leite.png"],
    [{"pos": (500, 60, 300, 50), "name": "galao de leite", "price": 10, "cps": 0.5}, "/home/tony/pintows/programs/cockclicker/items/galao.png"],
    [{"pos": (500, 120, 300, 50), "name": "viagra", "price": 20, "cps": 2}, "/home/tony/pintows/programs/cockclicker/items/viagra.png"],
    [{"pos": (500, 180, 300, 50), "name": "mario (2px)", "price": 100, "cps": 15}, "/home/tony/pintows/programs/cockclicker/items/mario.png"],
    [{"pos": (500, 240, 300, 50), "name": "mineirinho", "price": 200, "cps": 40}, "/home/tony/pintows/programs/cockclicker/items/mineirinho.png"],
    [{"pos": (500, 300, 300, 50), "name": "gato do yl", "price": 500, "cps": 150}, "/home/tony/pintows/programs/cockclicker/items/gato.png"],
    [{"pos": (500, 360, 300, 50), "name": "barry", "price": 1000, "cps": 350}, "/home/tony/pintows/programs/cockclicker/items/barry.png"],
    [{"pos": (500, 420, 300, 50), "name": "surpresa (?)", "price": 2000, "cps": 1}, "/home/tony/pintows/programs/cockclicker/items/surpresa.png"],
]

ONE_SECOND = pygame.USEREVENT + 1
pygame.time.set_timer(ONE_SECOND, 1000)   # 1000 ms = 1 second


running = True
pressed = False

while running:
    pressed = False
    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:   # left click
                pressed = True
                if cock_rect.collidepoint(mouse_pos):
                    cocks += 1
        if event.type == ONE_SECOND:
            cocks += cps
    
    cocks = round(cocks, 1)
    cps = round(cps, 1)


    # Switch the displayed image
    if cock_rect.collidepoint(mouse_pos):
        cock = cock_big
    else:
        cock = cock_small

    # Update rect in case size changed
    cock_rect = cock.get_rect(center=old_center)

    screen.fill((71, 28, 18))
    screen.blit(cock, cock_rect)

    # update cocks and cps
    cocks_text = font.render(f"cocks: {cocks}", False, (255, 255, 255))
    cps_text = font.render(f"cps: {cps}", False, (255, 255, 255))

    screen.blit(cocks_text, (30, 30))
    screen.blit(cps_text, (30, 60))

    # ui updating
    pygame.draw.rect(screen, (43, 17, 11), ui_rect)
    
    for button in ui_buttons:
        pygame.draw.rect(screen, (48, 21, 15), button[0]["pos"])

        button_image = pygame.image.load(button[1]).convert_alpha()
        button_image_rect = button_image.get_rect(topleft=(510, button[0]["pos"][1]+5))
        screen.blit(button_image, button_image_rect)

        button_rect = pygame.Rect(button[0]["pos"])

        button_text = font.render(button[0]["name"], False, (255, 255, 255))
        screen.blit(button_text, (560, button[0]["pos"][1]+12))

        button_price = font.render(str(button[0]["price"]), False, (200, 200, 200))
        screen.blit(button_price, (800-button_price.get_width()-20, button[0]["pos"][1]+12))

        if (pressed):
            if (button_rect.collidepoint(mouse_pos)):
                if (cocks >= button[0]["price"]):
                    cocks -= button[0]["price"]
                    cps += button[0]["cps"]

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
