import pygame
import os
import subprocess
import json
import random

os.environ["SDL_VIDEO_X11_NET_WM_BYPASS_COMPOSITOR"] = "0"
os.environ["SDL_VIDEO_X11_WMCLASS"] = "desktop"
os.environ["SDL_VIDEO_WINDOW_POS"] = "0, 0"

pygame.init()
screen = pygame.display.set_mode((1024, 740), pygame.NOFRAME)
clock = pygame.time.Clock()

DOUBLE_CLICK_TIME = 300   # ms
DRAG_THRESHOLD = 5        # pixels

last_click_time = 0
last_clicked_item = None
last_click_pos = (0, 0)

dragging = False
drag_item = None
drag_start_pos = (0, 0)

FONT = pygame.font.Font("/usr/local/share/fonts/Retro Gaming.ttf", size=24)

WALLPAPERS = [f for f in os.listdir("/home/tony/pintows/programs/wm/wallpapers") if f.endswith(".png")]

ICONS_DICTIONARY = {
    ".penisge": "penisge.png",
    ".mpenis3": "mpenis3.png",
}

def random_wallpaper(wallpapers):
    wallpaper = random.choice(wallpapers)
    wallpaper = pygame.image.load("/home/tony/pintows/programs/wm/wallpapers/"+wallpaper).convert_alpha()
    return wallpaper

wallpaper = random_wallpaper(WALLPAPERS)

def dist(a, b):
    return ((a[0] - b[0])**2 + (a[1] - b[1])**2) ** 0.5

def get_item_at_pos(pos, items):
    for item in items:
        if item.rect.collidepoint(pos):
            return item
    return None

class RightClickButton:
    def __init__(self, position):
        self.position = position
        self.buttons = {
            "mudar bg": "wallpaper",
            "mudar he": "cmd",
            "creditos": "credits",
            "10 reais": "surprise"
        }
        self.width = 150
        self.height = 50*len(self.buttons)-5
        self.button_rects = []
    
    def draw(self, screen):
        main_rect = pygame.Rect(self.position[0], self.position[1], self.width, self.height)
        
        pygame.draw.rect(screen, (100, 100, 100), main_rect)
        
        self.button_rects = []
        for i in range(len(self.buttons)):
            btn_rect = pygame.Rect(self.position[0], self.position[1]+i*50-5, self.width, 45)
            pygame.draw.rect(screen, (200, 200, 200), btn_rect)

            button = list(self.buttons.keys())[i]
            button_text = FONT.render(button, False, (0, 0, 0))
            button_text_height = button_text.get_height()
            screen.blit(button_text, (self.position[0], self.position[1]+i*50+(25-button_text_height)))

            self.button_rects.append({"rect": btn_rect, "command": list(self.buttons.values())[i]})
    
    def is_clicked(self, mouse_pos):
        for rect in self.button_rects:
            if rect["rect"].collidepoint(mouse_pos):
                return rect
        return None
        
        
        
        

class DesktopIcon:
    def __init__(self, name, extension, icon, position, command):
        self.name = name
        self.extension = extension
        self.icon = icon
        self.position = position
        self.command = command
        self.selected = False
        self.prevpos = position  # start with current position
        
        if extension == ".sex":
            self.icon_image = pygame.image.load(
                "/home/tony/pintows/programs/wm/icons/" + self.icon
            )

        elif extension in ICONS_DICTIONARY:
            self.icon_image = pygame.image.load(
                "/home/tony/pintows/programs/wm/icons/" + ICONS_DICTIONARY[extension]
            )

        else:
            # fallback icon
            self.icon_image = pygame.image.load(
                "/home/tony/pintows/programs/wm/icons/none.png"
            )

        
        self.rect = self.icon_image.get_rect(topleft=position)

    def draw(self, surface):
        if self.selected:
            background_rect = pygame.rect.Rect((self.position[0]-10, self.position[1]-12, 112, 112))
            pygame.draw.rect(surface, (0, 0, 255), background_rect, 2)  # borda simples
        
        surface.blit(self.icon_image, self.position)
        black_outline = FONT.render(self.name + self.extension, False, (0, 0, 0))
        text = FONT.render(self.name + self.extension, False, (255, 255, 255))
        text_width = black_outline.get_width()
        text_height = black_outline.get_height()

        surface.blit(black_outline, (self.position[0]+44-text_width/2, self.position[1] + 96))
        surface.blit(black_outline, (self.position[0]+44-text_width/2, self.position[1] + 100))
        surface.blit(black_outline, (self.position[0]+48-text_width/2, self.position[1] + 100))
        surface.blit(black_outline, (self.position[0]+48-text_width/2, self.position[1] + 96))
        surface.blit(text, (self.position[0]+46-text_width/2, self.position[1] + 98))

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

    def run_command(self):
        if self.command:
            subprocess.run(self.command, shell=True)




def convert_desktop_items_to_json(desktop_items):
    converted_items = []
    for item in desktop_items:
        item_dict = {"name": item.name, "extension": item.extension, "icon": item.icon, "position": item.position, "command": item.command}
        converted_items.append(item_dict)
    
    return converted_items

def convert_json_items_to_desktop(json_items):
    converted_items = []
    for item in json_items:
        converted_items.append(DesktopIcon(item["name"], item["extension"], item["icon"], tuple(item["position"]), item["command"]))
    
    return converted_items


with open("data.json", "r") as file:
    desktop_items = json.load(file)
    desktop_items = convert_json_items_to_desktop(desktop_items)

#desktop_items = [
#    DesktopIcon("cock clicker",  ".sex", "cockclicker.png", (0,   0), "sh /home/tony/pintows/programs/wm/games.sh cockclicker"),
#    DesktopIcon("pint", ".sex", "pint.png", (150, 0), "sh /home/tony/pintows/programs/wm/games.sh pint"),
#]

running = True
right_click = None

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # --- MOUSE DOWN ---
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = event.pos
            clicked_item = get_item_at_pos(mouse_pos, desktop_items)

            if clicked_item:
                now = pygame.time.get_ticks()

                # single selection (for now): clear others & select this one
                for item in desktop_items:
                    item.selected = False
                clicked_item.selected = True

                # store current positions as base for relative movement
                for item in desktop_items:
                    if item.selected:
                        item.prevpos = item.position

                # Check for double click
                if (last_clicked_item is clicked_item and
                    now - last_click_time <= DOUBLE_CLICK_TIME and
                    dist(mouse_pos, last_click_pos) <= DRAG_THRESHOLD):

                    print("DOUBLE CLICK on", clicked_item.name)
                    clicked_item.run_command()
                    last_click_time = 0  # reset

                else:
                    # Start potential drag
                    dragging = True
                    drag_item = clicked_item
                    drag_start_pos = mouse_pos

                    last_click_time = now
                    last_clicked_item = clicked_item
                    last_click_pos = mouse_pos
            else:
                if right_click:
                    click = right_click.is_clicked(mouse_pos)
                    if click:
                        right_click = None
                        if click["command"] == "wallpaper":
                            wallpaper = random_wallpaper(WALLPAPERS)
                        if click["command"] == "surprise":
                            subprocess.run("firefox https://www.youtube.com/watch?v=dQw4w9WgXcQ", shell=True)
                        if click["command"] == "credits":
                            subprocess.run("firefox https://www.github.com/domincmd", shell=True)
                            
                # click on empty space: clear selection
                for item in desktop_items:
                    item.selected = False
                right_click = None
                        

        # --- MOUSE MOTION (drag) ---
        if event.type == pygame.MOUSEMOTION and dragging and drag_item:
            mx, my = event.pos
            dx = mx - drag_start_pos[0]
            dy = my - drag_start_pos[1]

            if abs(dx) > DRAG_THRESHOLD or abs(dy) > DRAG_THRESHOLD:
                for item in desktop_items:
                    if item.selected:
                        new_x = item.prevpos[0] + dx
                        new_y = item.prevpos[1] + dy
                        item.position = (new_x, new_y)
                        item.rect.topleft = item.position  # update hitbox

        # --- MOUSE UP ---
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if dragging and drag_item:
                if dist(event.pos, drag_start_pos) <= DRAG_THRESHOLD:
                    # treat as single click
                    print("SINGLE CLICK on", drag_item.name)
                    # (you can run something here if you want single-click behavior)
            with open("data.json", "w") as file: #save things
                json.dump(convert_desktop_items_to_json(desktop_items), file, indent=4)
            dragging = False
            drag_item = None
        
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            print("RIGHT CLICK")
            mouse_pos = event.pos
            clicked_item = get_item_at_pos(mouse_pos, desktop_items)
            if clicked_item is None:
                print("NOTHING")
                right_click = RightClickButton(mouse_pos)

            

    screen.blit(wallpaper, (0, 0))

    for item in desktop_items:
        item.draw(screen)
    
    if right_click:
        right_click.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()