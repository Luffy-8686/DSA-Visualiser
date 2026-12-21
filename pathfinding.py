import pygame
from collections import deque

EMPTY_COLOR   = (30, 30, 36)     # Unvisited cell
WALL_COLOR    = (113, 113, 122)  # Obstacle / Wall
START_COLOR   = (249, 115, 22)   # Tangerine
END_COLOR     = (56, 189, 248)   # Sky Blue
VISITED_COLOR = (139, 92, 246)   # Violet
OPEN_COLOR    = (236, 72, 153)   # Magenta (frontier)
PATH_COLOR    = (34, 197, 94)    # Emerald Green (shortest path)
GRID_COLOR    = (50, 50, 58)     # Subtle grid lines

class Node:
    def __init__(self,row,col,width,total_rows):
        self.row=row
        self.col=col
        self.x=col*width
        self.y=row*width
        self.color=EMPTY_COLOR
        self.neighbors=[]
        self.width=width
        self.total_rows=total_rows

    def is_start(self):
        return self.color == START_COLOR

    def is_end(self):
        return self.color == END_COLOR

    def is_wall(self):
        return self.color==WALL_COLOR

    def make_wall(self):
        self.color=WALL_COLOR
    def make_start(self):
        self.color=START_COLOR
    def make_end(self):
        self.color=END_COLOR
    def make_visited(self):
        self.color=VISITED_COLOR
    def make_open(self):
        self.color=OPEN_COLOR
    def make_path(self):
        self.color=PATH_COLOR
    def reset(self):
        self.color=EMPTY_COLOR

    def draw(self,screen):
        pygame.draw.rect(screen,self.color,(self.x,self.y,self.width,self.width))

    def update_neighbors(self,grid):
        self.neighbors=[]
        #down
        if self.row<self.total_rows-1 and not grid[self.row+1][self.col].is_wall():
            self.neighbors.append(grid[self.row+1][self.col])
        #up
        if self.row>0 and not grid[self.row-1][self.col].is_wall():
            self.neighbors.append(grid[self.row-1][self.col])
        #right
        if self.col<self.total_rows-1 and not grid[self.row][self.col+1].is_wall():
            self.neighbors.append(grid[self.row][self.col+1])
        #left
        if self.col>0 and not grid[self.row][self.col-1].is_wall():
            self.neighbors.append(grid[self.row][self.col-1])

def make_grid(rows,grid_width):
    grid=[]
    gap=grid_width//rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            node=Node(i,j,gap,rows)
            grid[i].append(node)
    return grid

def draw_grid_lines(screen, rows, grid_width):
    gap = grid_width // rows
    for i in range(rows + 1):
        pygame.draw.line(screen, GRID_COLOR, (0, i * gap), (grid_width, i * gap))
        pygame.draw.line(screen, GRID_COLOR, (i * gap, 0), (i * gap, grid_width))

def draw_board(screen,grid,rows,grid_width):
    screen.fill(EMPTY_COLOR)
    for row in grid:
        for node in row:
            node.draw(screen)
    draw_grid_lines(screen,rows,grid_width)
    pygame.display.update()

def get_clicked_pos(pos, rows, grid_width):
    gap = grid_width // rows
    y, x = pos
    row = y // gap
    col = x // gap
    return col,row

def reconstruct_path(came_from,current,start,end):
    while current in came_from:
        current=came_from[current]
        if current!=start and current!=end:
            current.make_path()
        yield "Path"

def bfs(grid, start, end):
    queue = deque([start])
    visited = {start}
    came_from = {}

    while queue:
        current = queue.popleft()

        if current == end:
            yield from reconstruct_path(came_from, end, start, end)
            start.make_start()
            end.make_end()
            return True

        for neighbor in current.neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)
                if neighbor != end:
                    neighbor.make_open()

        if current != start:
            current.make_visited()
        yield "search"

    return False
   
#Main func 
if __name__=="__main__":
    pygame.init()
    WIDTH=625
    ROWS=25
    WIN=pygame.display.set_mode((WIDTH,WIDTH))
    pygame.display.set_caption("Pathfinding Visualizer")
    grid=make_grid(ROWS,WIDTH)
    draw_board(WIN,grid,ROWS,WIDTH)
    running=True
    clock=pygame.time.Clock()

    start=None
    end=None
    algo_gen=None
    running_algo=False

    while running:
        clock.tick(10)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            if event.type==pygame.KEYDOWN:
                if event.key == pygame.K_b and start and end and not running_algo:
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                    algo_gen = bfs(grid, start, end)
                    running_algo = True

                if event.key == pygame.K_c:  # Clear grid
                    start = None
                    end = None
                    grid = make_grid(ROWS, WIDTH)
                    algo_gen = None
                    running_algo = False

        if not running_algo:
            if pygame.mouse.get_pressed()[0]:  
                row, col = get_clicked_pos(pygame.mouse.get_pos(), ROWS, WIDTH)
                if 0 <= row < ROWS and 0 <= col < ROWS:
                    node = grid[row][col]
                    if not start and node != end:
                        start = node
                        start.make_start()
                    elif not end and node != start:
                        end = node
                        end.make_end()
                    elif node != start and node != end:
                        node.make_wall()

            elif pygame.mouse.get_pressed()[2]:
                row, col = get_clicked_pos(pygame.mouse.get_pos(), ROWS, WIDTH)
                if 0 <= row < ROWS and 0 <= col < ROWS:
                    node = grid[row][col]
                    node.reset()
                    if node == start:
                        start = None
                    elif node == end:
                        end = None

        if running_algo:
            try:
                next(algo_gen)
            except StopIteration as e:
                running_algo = False
                algo_gen = None
                if e.value is False:
                    print("No Path Found")

        clock.tick(10)
        draw_board(WIN,grid,ROWS,WIDTH)
        
        if pygame.mouse.get_pressed()[0]:
            row, col = get_clicked_pos(pygame.mouse.get_pos(), ROWS, WIDTH)
            if 0 <= row < ROWS and 0 <= col < ROWS:
                node = grid[row][col]
                if not start and node != end:
                    start = node
                    start.make_start()
                elif not end and node != start:
                    end = node
                    end.make_end()
                elif node != start and node != end:
                    node.make_wall()

        elif pygame.mouse.get_pressed()[2]:
            row, col = get_clicked_pos(pygame.mouse.get_pos(), ROWS, WIDTH)
            if 0 <= row < ROWS and 0 <= col < ROWS:
                node = grid[row][col]
                node.reset()
                if node == start:
                    start = None
                elif node == end:
                    end = None

    #kale
pygame.quit()