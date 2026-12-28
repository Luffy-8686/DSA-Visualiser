import pygame,heapq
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
    x, y = pos
    return y // gap, x // gap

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

def dijkstra(grid, start, end):
    count = 0
    pq = [(0, count, start)]
    came_from = {}
    dist = {node: float("inf") for row in grid for node in row}
    dist[start] = 0
    visited = set()

    while pq:
        _, _, current = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == end:
            yield from reconstruct_path(came_from, end, start, end)
            start.make_start()
            end.make_end()
            return True

        for neighbor in current.neighbors:
            new_dist = dist[current] + 1  # every step costs 1 on an unweighted grid
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                came_from[neighbor] = current
                count += 1
                heapq.heappush(pq, (new_dist, count, neighbor))
                if neighbor != end:
                    neighbor.make_open()

        if current != start:
            current.make_visited()
        yield "search"

    return False

def clear_search(grid, start, end):
    for row in grid:
        for node in row:
            if not node.is_wall() and node != start and node != end:
                node.reset()

def run_pathfinding(screen):
    WIDTH = 625
    ROWS = 25
    grid = make_grid(ROWS, WIDTH)
    draw_board(screen, grid, ROWS, WIDTH)
    running = True
    clock = pygame.time.Clock()

    start = None
    end = None
    algo_gen = None
    running_algo = False
    frame_count = 0
    step_delay = 4
    no_path=False
    banner_font = pygame.font.SysFont("consolas", 32, bold=True)

    while running:
        pygame.display.set_caption(f"Pathfinding Visualizer | speed: {26 - step_delay}")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.key == pygame.K_b and start and end and not running_algo:
                    for row in grid:
                        for node in row:
                            clear_search(grid, start, end)
                            no_path=False
                            node.update_neighbors(grid)
                    algo_gen = bfs(grid, start, end)
                    running_algo = True

                if event.key == pygame.K_d and start and end and not running_algo:
                    for row in grid:
                        for node in row:
                            clear_search(grid, start, end)
                            no_path=False
                            node.update_neighbors(grid)
                    algo_gen = dijkstra(grid, start, end)
                    running_algo = True

                if event.key == pygame.K_c:  # Clear grid
                    start = None
                    end = None
                    grid = make_grid(ROWS, WIDTH)
                    algo_gen = None
                    running_algo = False
                    no_path=False

                if event.key == pygame.K_UP:
                    step_delay = max(1, step_delay - 1)
                elif event.key == pygame.K_DOWN:
                    step_delay = min(25, step_delay + 1)

        #running_algo block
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
                if frame_count % step_delay == 0:
                    next(algo_gen)
            except StopIteration as e:
                running_algo = False
                algo_gen = None
                if e.value is False:
                    no_path = True

        draw_board(screen, grid, ROWS, WIDTH)
        if no_path:
            msg = banner_font.render("No Path Found!", True, (255, 255, 255))
            bg_rect = msg.get_rect(center=(WIDTH // 2, WIDTH // 2)).inflate(30, 20)
            pygame.draw.rect(screen, (244, 63, 94), bg_rect, border_radius=10)
            screen.blit(msg, msg.get_rect(center=(WIDTH // 2, WIDTH // 2)))
        clock.tick(60)
        frame_count += 1
        pygame.display.update()

if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((625, 625))
    run_pathfinding(screen)
    pygame.quit()