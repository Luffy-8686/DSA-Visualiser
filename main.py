from sorting import bubblesort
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
num_bars = 51
bar_width=(x-40)//num_bars
start_x = (x-num_bars*bar_width)//2
bottom_pad=20
bars = [random.randint(20,500) for i in range(num_bars)]

MIN_VAL, MAX_VAL = 20, 500
LOW_COLOR = (16, 185, 129)
HIGH_COLOR = (250, 204, 21)
MIN_W, MIN_H = 500, 350

pygame.display.set_caption("Algorithm Visualizer")
sorting= False
sorting_gen=None
active_indices=()
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running= False
        if event.type == pygame.VIDEORESIZE:
            x, y = max(MIN_W, event.w), max(MIN_H, event.h)
            if event.w < MIN_W or event.h < MIN_H:
                screen = pygame.display.set_mode((x, y), pygame.RESIZABLE)
            bar_width = (x - 40) // num_bars
            start_x = (x - num_bars * bar_width) // 2
        try:
            if event.type == pygame.KEYDOWN: 
                if event.key == pygame.K_SPACE:
                    if sorting_gen==None:
                        sorting_gen=bubblesort(bars)
                        sorting= not sorting
        except StopIteration:
            print("No more steps available.")
        if event.type == pygame.KEYUP: 
            if event.key == pygame.K_r:
                bars = [random.randint(20,500) for i in range(num_bars)]
                sorting= False
                sorting_gen=None
                active_indices=()

    if sorting:
        try:
            active_indices=next(sorting_gen)
        except StopIteration:
            sorting= False
            sorting_gen=None
            active_indices=()

    screen.fill((30,30,30))

    for i, val in enumerate(bars):
        rect_x = start_x + i * bar_width
        max_bar_height = y - bottom_pad-40
        scaled_val = int((val/MAX_VAL) * max_bar_height)
        rect_y = y - scaled_val - bottom_pad

        if active_indices and i==active_indices[0]:
            color=(239, 68, 68)
        elif active_indices and i==active_indices[1]:
            color=(56, 189, 248)
        else:
            color = get_bar_color(val)
        pygame.draw.rect(screen, color, (rect_x, rect_y, max(1,bar_width - 2), scaled_val), border_top_left_radius=4, border_top_right_radius=4)

    pygame.draw.line(screen,(160, 165, 175),(start_x-5,y-bottom_pad),(x-start_x+3,y-bottom_pad),3)
    pygame.draw.circle(screen,(160, 165, 175),(start_x-4,y-bottom_pad+1),1)
    pygame.draw.circle(screen,(160, 165, 175),(x-start_x+3,y-bottom_pad+1),1)

    pygame.display.flip()
    clock.tick(20)

pygame.quit()