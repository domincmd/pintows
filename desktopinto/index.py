import pygame
import os

pygame.init()

# === Window ===
SCREEN_W, SCREEN_H = 1024, 768
screen = pygame.display.set_mode((SCREEN_W, SCREEN_H))
pygame.display.set_caption("Rice Desktop")

clock = pygame.time.Clock()

# === Load wallpaper ===
def load_wallpaper(path):
    img = pygame.image.load(path).convert()
    return pygame.transform.scale(img, (SCREEN_W, SCREEN_H))

wallpaper = load_wallpaper("/home/felipe/wallpapers/japan.jpeg")  # <- replace with your own

# === File System Dictionary ===
# Each entry represents a file on the desktop
# You can replace icon with image paths later
files = {
    "notes.txt":   {"icon": None, "pos": (50, 50)},
    "project.py":  {"icon": None, "pos": (50, 140)},
    "music.mp3":   {"icon": None, "pos": (50, 230)},
    "folder":      {"icon": None, "pos": (150, 50), "type": "folder"},
}

# === Simple rectangle icon renderer ===
def draw_file(name, info):
    x, y = info["pos"]
    file_rect = pygame.Rect(x, y, 80, 100)

    # Draw fake icon (replace with images later)
    pygame.draw.rect(screen, (240, 240, 240), (x, y, 80, 80), border_radius=10)

    # Text
    font = pygame.font.Font(None, 22)
    text = font.render(name, True, (255, 255, 255))
    text_rect = text.get_rect(center=(x + 40, y + 95))
    screen.blit(text, text_rect)

    return file_rect

# === Detect clicking a file ===
def get_clicked_file(mouse_pos):
    for name, info in files.items():
        x, y = info["pos"]
        rect = pygame.Rect(x, y, 80, 100)
        if rect.collidepoint(mouse_pos):
            return name
    return None


# ======================
#       MAIN LOOP
# ======================
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Clicking files
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            clicked = get_clicked_file(event.pos)
            if clicked:
                print("Clicked:", clicked)

    # === DRAW ===
    screen.blit(wallpaper, (0, 0))

    # Draw every file
    for name, info in files.items():
        draw_file(name, info)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
