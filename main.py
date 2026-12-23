import sorting as sorting_
import pathfinding as pathfinding_
import pygame
import random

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

def ask_num_bars(screen):
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("consolas", 26, bold=True)
    input_font = pygame.font.SysFont("consolas", 32, bold=True)
    hint_font = pygame.font.SysFont("consolas", 16)

    user_text = "50"
    error_msg = ""

    while True:
        w, h = screen.get_size()
        screen.fill(BG_COLOR)

        title = title_font.render("Enter number of bars (10 - 100)", True, (240, 240, 255))
        screen.blit(title, title.get_rect(center=(w // 2, h // 2 - 75)))

        box = pygame.Rect(w // 2 - 100, h // 2 - 30, 200, 60)
        pygame.draw.rect(screen, (38, 38, 44), box, border_radius=10)
        pygame.draw.rect(screen, LOW_COLOR, box, width=2, border_radius=10)

        txt = input_font.render(user_text, True, (255, 255, 255))
        screen.blit(txt, txt.get_rect(center=box.center))

        if error_msg:
            err = hint_font.render(error_msg, True, (244, 63, 94))
            screen.blit(err, err.get_rect(center=(w // 2, h // 2 + 52)))

        hint = hint_font.render("Enter to start  |  Esc for menu", True, LINE_COLOR)
        screen.blit(hint, hint.get_rect(center=(w // 2, h // 2 + 88)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                elif event.key == pygame.K_RETURN:
                    if user_text.isdigit() and 10 <= int(user_text) <= 500:
                        return int(user_text)
                    error_msg = "Please enter a whole number between 10 and 500."
                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                    error_msg = ""
                elif event.unicode.isdigit() and len(user_text) < 3:
                    user_text += event.unicode
                    error_msg = ""

        pygame.display.flip()
        clock.tick(60)

def run_sorting(screen):
    def get_bar_color(val):
        t = (val - MIN_VAL) / (MAX_VAL - MIN_VAL)
        r = int(LOW_COLOR[0] + (HIGH_COLOR[0] - LOW_COLOR[0]) * t)
        g = int(LOW_COLOR[1] + (HIGH_COLOR[1] - LOW_COLOR[1]) * t)
        b = int(LOW_COLOR[2] + (HIGH_COLOR[2] - LOW_COLOR[2]) * t)
        return (r, g, b)

    def update_fonts(win_w):
        scale=win_w/800
        title_size = max(14,min(36, int(22 * scale)))
        info_size = max(10,min(26, int(16 * scale)))
        return (pygame.font.SysFont("consolas", title_size, bold=True),
                pygame.font.SysFont("consolas", info_size))

    def draw_wrapped_text(surface, text, font, color, start_x, start_y, max_w, line_gap=4):
        words = text.split(" ")
        lines = []
        current = ""

        for word in words:
            test = f"{current} {word}".strip()
            if font.size(test)[0] <= max_w:
                current = test
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)

        y_pos = start_y
        for line in lines:
            surf = font.render(line, True, color)
            surface.blit(surf, (start_x, y_pos))
            y_pos += surf.get_height() + line_gap

        return y_pos #Y ni chelli value

    x, y = screen.get_size()
    running = True
    clock=pygame.time.Clock()
    
    result = ask_num_bars(screen)
    if result in ("quit", "menu"):
        return result
    num_bars = result

    bar_width=(x-40)//num_bars
    start_x = (x-num_bars*bar_width)//2
    bottom_pad=20
    bars = [random.randint(20,500) for i in range(num_bars)]

    BG_COLOR      = (24, 24, 27)     # Dark Zinc
    LOW_COLOR     = (249, 115, 22)   # Tangerine
    HIGH_COLOR    = (236, 72, 153)   # Magenta
    COMPARE_COLOR = (56, 189, 248)   # Sky Blue
    SWAP_COLOR    = (255, 255, 255)  # Crisp White
    PIVOT_COLOR   = (250, 204, 21)   # Gold
    SWEEP_COLOR   = (34, 197, 94)    # Emerald Green
    LINE_COLOR    = (113, 113, 122)  # Warm Gray
    MIN_VAL, MAX_VAL = 20, 500
    MIN_W, MIN_H = 500, 350

    title_font, info_font = update_fonts(x)

    pygame.display.set_caption(f"Algorithm Visualizer")
    sorting= False
    sorting_gen=None
    active_indices=()
    active_action=None
    frame_count=0
    sorted_sweep = -1
    step_delay=4
    x_offsets=[0.0]*num_bars

    current_algo=sorting_.bubble_sort
    algorithms = {
        pygame.K_1: sorting_.bubble_sort,
        pygame.K_2: sorting_.insertion_sort,
        pygame.K_3: sorting_.selection_sort,
        pygame.K_4: sorting_.merge_sort,
        pygame.K_5: sorting_.quick_sort,
    }
    algo_info = {
        sorting_.bubble_sort: ("Bubble Sort", f"O(n²)"),
        sorting_.insertion_sort: ("Insertion Sort", f"O(n²)"),
        sorting_.selection_sort: ("Selection Sort", f"O(n²)"),
        sorting_.merge_sort: ("Merge Sort", f"O(n log n)"),
        sorting_.quick_sort: ("Quick Sort", f"O(n log n)"),
    }
    comparisons=0
    swaps=0

    while running:

        pygame.display.set_caption(f"Algorithm Visualizer | Speed: {26 - step_delay}")

        screen.fill(BG_COLOR)
        name, big_o = algo_info[current_algo]
        scale=x/800
        line2_y=14 + int(30*scale)
        top_margin = max(65, int(95*scale))
        line1 = title_font.render(f"{name}  |  Time: {big_o}  |  Speed: {26 - step_delay}", True, (240, 240, 255))
        # line2 = info_font.render(f"Comparisons: {comparisons}   Swaps: {swaps}   |   [1-5] Algo  [Space] Run/Pause  [R] Reset  [Up/Down] Speed", True, (161, 161, 170))
        line2_text = f"Comparisons: {comparisons}   Writes/Swaps: {swaps}   |   Algo Select: [1-5] | Run/Pause: [Space] | Reset: [R] | Speed: [Up/Down]"
        bottom_y = draw_wrapped_text(screen, line2_text, info_font, (161, 161,170), 20, line2_y, x - 40)
        screen.blit(line1, (20, 14))
        # screen.blit(line2, (20, line2_y))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                # running= False
                return "quit"
            if event.type == pygame.VIDEORESIZE:
                x, y = max(MIN_W, event.w), max(MIN_H, event.h)
                if event.w < MIN_W or event.h < MIN_H:
                    screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)
                bar_width = (x - 40) // num_bars
                start_x = (x - num_bars * bar_width) // 2
                title_font, info_font = update_fonts(x)
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
 
                if event.key == pygame.K_SPACE:
                    if sorting_gen==None:
                        sorting_gen=current_algo(bars)
                        sorted_sweep = -1
                    sorting= not sorting
                    
                if not sorting and event.key in algorithms:
                    current_algo=algorithms[event.key]
                    sorting_gen=None
                    active_indices=()
                    active_action=None
                    comparisons=0
                    swaps=0
                    x_offsets=[0.0]*num_bars
                    sorted_sweep=-1
                
            if event.type == pygame.KEYUP: 

                if event.key == pygame.K_r:
                    bars = [random.randint(20,500) for i in range(num_bars)]
                    sorting= False
                    sorting_gen=None
                    active_indices=()
                    active_action=None
                    x_offsets=[0.0]*num_bars
                    sorted_sweep = -1
                    comparisons=0
                    swaps=0

                if event.key==pygame.K_UP:
                    step_delay=max(1,step_delay-1)
                elif event.key==pygame.K_DOWN:
                    step_delay=min(25,step_delay+1)

        if sorting:
            try:
                if frame_count % step_delay == 0: 
                    active_indices, active_action=next(sorting_gen)
                    if active_action == "compare":
                        comparisons += 1
                    elif active_action in ("swap", "insert", "shift", "merge", "overwrite"):
                        swaps += 1
                    if active_action == "swap":
                        idx1, idx2 = active_indices[0], active_indices[1]
                        dist = (idx2 - idx1) * bar_width
                        x_offsets[idx1] += dist   # starts at idx2's old spot, slides to idx1
                        x_offsets[idx2] -= dist   # starts at idx1's old spot, slides to idx2
                        # swaps += 1
            except StopIteration:
                sorting= False
                sorting_gen=None
                active_indices=()
                active_action=None
                sorted_sweep=0

        is_swap = active_action in ("swap", "insert", "shift", "merge", "overwrite")

        if is_swap:
            first_active_color = SWAP_COLOR
        else:
            first_active_color = COMPARE_COLOR

        for i, val in enumerate(bars):
            rect_x = start_x + i * bar_width + int(x_offsets[i])
            max_bar_height = y-bottom_pad-(bottom_y+15)
            scaled_val = int((val/MAX_VAL) * max_bar_height)
            lift = 0
            if active_indices and i in active_indices[:2]:
                lift = 10 if is_swap else 5
            rect_y = y - scaled_val - bottom_pad - lift

            if i <= sorted_sweep:
                color = SWEEP_COLOR
            elif active_indices and i==active_indices[0]:
                color=first_active_color
            elif len(active_indices)>2 and i == active_indices[2]:
                color=PIVOT_COLOR
            elif active_indices and i==active_indices[1]:
                color=COMPARE_COLOR
            else:
                color = get_bar_color(val)
            pygame.draw.rect(screen, color, (rect_x, rect_y, max(1,bar_width - 2), scaled_val), border_top_left_radius=4, border_top_right_radius=4)

        decay=0.2**(1/step_delay)
        for i in range(num_bars):
            x_offsets[i] *= decay
            if abs(x_offsets[i]) < 0.5:
                x_offsets[i] = 0.0

        if 0 <= sorted_sweep < num_bars:
            sorted_sweep += 1

        pygame.draw.line(screen, LINE_COLOR, (start_x-5,y-bottom_pad), (x-start_x+3,y-bottom_pad), 3)
        pygame.draw.circle(screen, LINE_COLOR, (start_x-4,y-bottom_pad+1), 1)
        pygame.draw.circle(screen, LINE_COLOR, (x-start_x+3,y-bottom_pad+1), 1)

        if active_indices:
            marker_y = y - bottom_pad + 10
            marker_colors = [first_active_color, COMPARE_COLOR]
            for idx, m_color in zip(active_indices, marker_colors):
                cx = start_x + idx * bar_width + (bar_width - 2) // 2
                pygame.draw.circle(screen, m_color, (cx, marker_y), 4)

        pygame.display.flip()
        clock.tick(60)
        frame_count += 1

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
            mode = run_sorting(screen)
        elif mode == "pathfinding":
            screen = pygame.display.set_mode((625, 625))
            mode = pathfinding_.run_pathfinding(screen)

    pygame.quit()

if __name__ == "__main__":
    main()
