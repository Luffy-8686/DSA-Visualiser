# DSA Visualiser

An interactive **Sorting & Pathfinding Algorithm Visualizer** built with Python and Pygame.

<!-- Add your demo GIF/screenshots here:
![Demo](demo.gif)
-->

## Features

### Sorting Visualizer (`main.py` & `sorting.py`)
- **5 Algorithms:** Bubble Sort, Insertion Sort, Selection Sort, Merge Sort, and Quick Sort (with Gold pivot highlighting)
- **Live Dashboard:** Algorithm name, Big-O time complexity, real-time **Comparisons** & **Writes/Swaps** counters, and speed level
- **Animations:** Horizontal swap-slide animation synced to speed, active-bar lift, baseline marker dots, height-based gradient, and green completion sweep
- **Responsive UI:** Resizable window (`500×350` min) with auto-scaling bars, fonts, and wrapped controls

### Pathfinding Visualizer (`pathfinding.py`)
- **Interactive 25×25 OOP Grid:** Click & drag to place **Start → End → Walls**, right-click to erase
- **2 Algorithms:** Breadth-First Search (`collections.deque`) and Dijkstra's Algorithm (`heapq`)
- **Visual Feedback:** Live frontier expansion, shortest-path reconstruction, re-run on the same maze, and on-screen `"No Path Found!"` alert

### Unified Menu
- Seamless switching between **Sorting Mode** and **Pathfinding Mode** (`Esc` to return to the menu)

## Complexity Summary
| Algorithm | Time Complexity | Data Structure / Approach |
|---|---|---|
| Bubble Sort | `O(n²)` | Adjacent swaps |
| Insertion Sort | `O(n²)` | Shift & insert |
| Selection Sort | `O(n²)` | Find minimum & swap |
| Merge Sort | `O(n log n)` | Divide & conquer |
| Quick Sort | `O(n log n)` avg | Partition around pivot |
| BFS | `O(V + E)` | `collections.deque` (FIFO queue) |
| Dijkstra | `O((V + E) log V)` | `heapq` (min-priority queue) |

## Controls
| Mode | Key / Input | Action |
|---|---|---|
| **Menu** | `1` / `2` or Click | Launch Sorting / Pathfinding |
| **Sorting** | `1` – `5` | Select algorithm |
| **Sorting** | `Space` | Start / Pause |
| **Sorting** | `R` | New random array & reset |
| **Pathfinding** | Left Click / Drag | Place Start → End → Walls |
| **Pathfinding** | Right Click / Drag | Erase node / wall |
| **Pathfinding** | `B` / `D` | Run BFS / Dijkstra |
| **Pathfinding** | `C` | Clear entire grid |
| **Both** | `Up` / `Down` | Adjust speed |
| **Both** | `Esc` | Return to Main Menu |

## Setup & Run
```bash
git clone https://github.com/Luffy-8686/DSA-Visualiser.git
cd DSA-Visualiser
pip install pygame
python main.py
```

## License
MIT
