# Artificial life and evolutionary computation
Artificial life studies lifelike processes in computational, physical or chemical systems. Cellular automata use local update rules; complex global patterns may emerge without global coordination.

## Game of Life
For a cell with n living Moore-neighborhood neighbors, the next state is alive when n=3, or when it is currently alive and n=2. Updates are simultaneous. A horizontal three-cell blinker becomes vertical after one step and returns after two. A glider translates diagonally after four steps on an unbounded grid.

## Evolutionary search
For candidate x and objective F(x), variation proposes x′; selection determines which candidate persists. `evolve()` uses a seeded (1+1) hill-climber on bit strings with $F(x)=\sum_i x_i$. It accepts equal or improved fitness. On this simple objective each accepted beneficial flip moves toward the global optimum n. On rugged objectives it can become trapped at local maxima. This is not biological evolution in full: no populations, crossover or ecosystem dynamics are modeled.

## Optional exploration
Open the HTML Life laboratory and draw a pattern, step, run or reset. Compare still lifes, oscillators, gliders and random soups. The browser uses periodic boundaries; the Python implementation uses an unbounded sparse grid. Boundary choices change long-term behavior. Try alternative birth/survival rules in a separate copy. Compare hill climbing to random search on a fixed evaluation budget; log seeds and results. Keep experimental programs isolated, with bounded resources and no autonomous replication or external access.

Further reading: Melanie Mitchell, *An Introduction to Genetic Algorithms*; Martin Gardner's October 1970 Scientific American Mathematical Games column on Life.
