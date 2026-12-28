import sorting as sorting_
import pathfinding as pathfinding_
import pygame

BG_COLOR      = (24, 24, 27)     # Dark Zinc
LOW_COLOR     = (249, 115, 22)   # Tangerine
HIGH_COLOR    = (236, 72, 153)   # Magenta
COMPARE_COLOR = (56, 189, 248)   # Sky Blue
SWAP_COLOR    = (255, 255, 255)  # Crisp White
PIVOT_COLOR   = (250, 204, 21)   # Gold
SWEEP_COLOR   = (34, 197, 94)    # Emerald Green
LINE_COLOR    = (113, 113, 122)  # Warm Gray

# def get_bar_color(val):
#     t = (val - MIN_VAL) / (MAX_VAL - MIN_VAL)
#     r = int(LOW_COLOR[0] + (HIGH_COLOR[0] - LOW_COLOR[0]) * t)
#     g = int(LOW_COLOR[1] + (HIGH_COLOR[1] - LOW_COLOR[1]) * t)
#     b = int(LOW_COLOR[2] + (HIGH_COLOR[2] - LOW_COLOR[2]) * t)
#     return (r, g, b)

# def update_fonts(win_w):
#     scale=win_w/800
#     title_size = max(14,min(36, int(22 * scale)))
#     info_size = max(10,min(26, int(16 * scale)))
#     return (pygame.font.SysFont("consolas", title_size, bold=True),
#             pygame.font.SysFont("consolas", info_size))

# def draw_wrapped_text(surface, text, font, color, start_x, start_y, max_w, line_gap=4):
#     words = text.split(" ")
#     lines = []
#     current = ""

#     for word in words:
#         test = f"{current} {word}".strip()
#         if font.size(test)[0] <= max_w:
#             current = test
#         else:
#             if current:
#                 lines.append(current)
#             current = word
#     if current:
#         lines.append(current)

#     y_pos = start_y
#     for line in lines:
#         surf = font.render(line, True, color)
#         surface.blit(surf, (start_x, y_pos))
#         y_pos += surf.get_height() + line_gap

#     return y_pos #Y ni chelli value

def run_menu(screen):
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("consolas", 42, bold=True)
    btn_font = pygame.font.SysFont("consolas", 24, bold=True)
    sub_font = pygame.font.SysFont("consolas", 16)
    pygame.display.set_caption("DSA Visualizer")
    MIN_W, MIN_H = screen.get_size()

    while True:
        w, h = screen.get_size()
        screen.fill(BG_COLOR)

        # Title
        title = title_font.render("DSA Visualizer", True, (240, 240, 255))
        screen.blit(title, title.get_rect(center=(w // 2, h // 4)))

        # Centered button rects
        btn_w, btn_h = 360, 60
        sort_rect = pygame.Rect(w // 2 - btn_w // 2, h // 2 - 45, btn_w, btn_h)
        path_rect = pygame.Rect(w // 2 - btn_w // 2, h // 2 + 35, btn_w, btn_h)
        mouse_pos = pygame.mouse.get_pos()

        for rect, label, base_color in [
            (sort_rect, "[1]  Sorting Visualizer", LOW_COLOR),
            (path_rect, "[2]  Pathfinding Visualizer", COMPARE_COLOR),
        ]:
            hovered = rect.collidepoint(mouse_pos)
            color = (255, 255, 255) if hovered else base_color
            pygame.draw.rect(screen, color, rect, width=0 if hovered else 2, border_radius=10)
            txt = btn_font.render(label, True, BG_COLOR if hovered else (240, 240, 255))
            screen.blit(txt, txt.get_rect(center=rect.center))

        hint = sub_font.render("Click a mode or press 1 / 2   |   Esc to quit", True, LINE_COLOR)
        screen.blit(hint, hint.get_rect(center=(w // 2, h - 50)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "quit"
                if event.key == pygame.K_1:
                    return "sorting"
                if event.key == pygame.K_2:
                    return "pathfinding"
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if sort_rect.collidepoint(event.pos):
                    return "sorting"
                if path_rect.collidepoint(event.pos):
                    return "pathfinding"
            if event.type == pygame.VIDEORESIZE:
                x, y = max(MIN_W, event.w), max(MIN_H, event.h)
                if event.w < MIN_W or event.h < MIN_H:
                    screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)

        pygame.display.flip()
        clock.tick(60)

def main():
    pygame.init()
    screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
    mode = "menu"

    while mode != "quit":
        if mode == "menu":
            screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
            mode = run_menu(screen)
        elif mode == "sorting":
            screen = pygame.display.set_mode((800, 600), pygame.RESIZABLE)
            mode = sorting_.run_sorting(screen)
        elif mode == "pathfinding":
            screen = pygame.display.set_mode((625, 625))
            mode = pathfinding_.run_pathfinding(screen)

    pygame.quit()

if __name__ == "__main__":
    main()
