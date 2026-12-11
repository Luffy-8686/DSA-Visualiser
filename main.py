import sorting as sorting_
import pygame
import random

def get_bar_color(val):
    t = (val - MIN_VAL) / (MAX_VAL - MIN_VAL)
    r = int(LOW_COLOR[0] + (HIGH_COLOR[0] - LOW_COLOR[0]) * t)
    g = int(LOW_COLOR[1] + (HIGH_COLOR[1] - LOW_COLOR[1]) * t)
    b = int(LOW_COLOR[2] + (HIGH_COLOR[2] - LOW_COLOR[2]) * t)
    return (r, g, b)

pygame.init()
x,y=800,600
screen=pygame.display.set_mode((x,y),pygame.RESIZABLE)
running=True

clock=pygame.time.Clock()
num_bars = int(input("Enter the number of bars (between 10 and 100): "))
bar_width=(x-40)//num_bars
start_x = (x-num_bars*bar_width)//2
bottom_pad=20
bars = [random.randint(20,500) for i in range(num_bars)]
display_bars = bars.copy()

MIN_VAL, MAX_VAL = 20, 500
LOW_COLOR = (99, 102, 241)    # Indigo
HIGH_COLOR = (236, 72, 153)   # Pink
MIN_W, MIN_H = 500, 350

current_algo=sorting_.bubblesort
pygame.display.set_caption(f"Algorithm Visualizer - {current_algo.__name__.capitalize()}")
sorting= False
sorting_gen=None
active_indices=()
frame_count=0
sorted_sweep = -1
step_delay=4

while running:
    pygame.display.set_caption(f"Algorithm Visualizer - {current_algo.__name__.capitalize()} | Speed: {16 - step_delay}")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running= False
        if event.type == pygame.VIDEORESIZE:
            x, y = max(MIN_W, event.w), max(MIN_H, event.h)
            if event.w < MIN_W or event.h < MIN_H:
                screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)
            bar_width = (x - 40) // num_bars
            start_x = (x - num_bars * bar_width) // 2
        
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE:
                if sorting_gen==None:
                    sorting_gen=current_algo(bars)
                    sorted_sweep = -1
                sorting= not sorting
                
            if not sorting:
                if event.key == pygame.K_1:
                    current_algo=sorting_.bubblesort
                    sorting_gen=None
                elif event.key == pygame.K_2:
                    current_algo=sorting_.insertion_sort
                    sorting_gen=None
                elif event.key == pygame.K_3:
                    current_algo=sorting_.selection_sort
                    sorting_gen=None
                elif event.key == pygame.K_4:
                    current_algo=sorting_.merge_sort
                    sorting_gen=None
                elif event.key == pygame.K_5:
                    current_algo=sorting_.quick_sort
                    sorting_gen=None
            
        if event.type == pygame.KEYUP: 
            if event.key == pygame.K_r:
                bars = [random.randint(20,500) for i in range(num_bars)]
                display_bars = bars.copy()
                sorting= False
                sorting_gen=None
                active_indices=()
                sorted_sweep = -1
            if event.key==pygame.K_UP:
                step_delay=max(1,step_delay-1)
            elif event.key==pygame.K_DOWN:
                step_delay=min(25,step_delay+1)

    if sorting:
        try:
            if frame_count % step_delay == 0: 
                active_indices=next(sorting_gen)
        except StopIteration:
            sorting= False
            sorting_gen=None
            active_indices=()
            sorted_sweep=0

    screen.fill((30,30,30))

    for i in range(num_bars):
        display_bars[i] += (bars[i] - display_bars[i]) * 0.1

    if 0 <= sorted_sweep < num_bars:
        sorted_sweep += 0.5
    
    for i, val in enumerate(bars):
        rect_x = start_x + i * bar_width
        max_bar_height = y - bottom_pad-40
        scaled_val = int((display_bars[i]/MAX_VAL) * max_bar_height)
        rect_y = y - scaled_val - bottom_pad

        if i <= sorted_sweep:
            color = (34, 197, 94)  # Bright green wave
        elif active_indices and i==active_indices[0]:
            color=(239, 68, 68)
        elif active_indices and i==active_indices[1]:
            color=(56, 189, 248)
        elif len(active_indices)>2 and i == active_indices[2]:
            color=(250, 204, 21)
        else:
            color = get_bar_color(val)
        pygame.draw.rect(screen, color, (rect_x, rect_y, max(1,bar_width - 2), scaled_val), border_top_left_radius=4, border_top_right_radius=4)

    pygame.draw.line(screen,(160, 165, 175),(start_x-5,y-bottom_pad),(x-start_x+3,y-bottom_pad),3)
    pygame.draw.circle(screen,(160, 165, 175),(start_x-4,y-bottom_pad+1),1)
    pygame.draw.circle(screen,(160, 165, 175),(x-start_x+3,y-bottom_pad+1),1)

    if active_indices:
        marker_y = y - bottom_pad + 10
        for idx, m_color in zip(active_indices, [(239, 68, 68), (56, 189, 248)]):
            cx = start_x + idx * bar_width + (bar_width - 2) // 2
            pygame.draw.circle(screen, m_color, (cx, marker_y), 4)

    pygame.display.flip()
    clock.tick(60)
    frame_count += 1

pygame.quit()