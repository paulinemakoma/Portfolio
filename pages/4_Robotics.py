import heapq
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Robotics Motion Planning", page_icon="🤖", layout="wide")
st.title("🤖 Robotics Motion Planning")
st.caption("Interactive A* pathfinding demo.")

N = 20
start, goal = (0,0), (N-1,N-1)
base_obstacles = {(4,4),(4,5),(4,6),(4,7),(4,8),(8,8),(9,8),(10,8),(11,8),
                  (12,8),(12,9),(12,10),(12,11),(12,12),(6,14),(7,14),(8,14),(9,14)}

def h(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(start, goal, obstacles):
    q = [(0,start)]
    parent = {start: None}
    cost = {start: 0}
    while q:
        _, cur = heapq.heappop(q)
        if cur == goal:
            break
        x,y = cur
        for nxt in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
            if not (0 <= nxt[0] < N and 0 <= nxt[1] < N) or nxt in obstacles:
                continue
            new = cost[cur] + 1
            if nxt not in cost or new < cost[nxt]:
                cost[nxt] = new
                heapq.heappush(q, (new + h(nxt, goal), nxt))
                parent[nxt] = cur
    if goal not in parent:
        return []
    path, cur = [], goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]

density = st.slider("Additional random obstacle density", 0.0, 0.25, 0.05, 0.01)
seed = st.number_input("Random seed", 0, 9999, 42)
rng = np.random.default_rng(seed)
obstacles = set(base_obstacles)
for x in range(N):
    for y in range(N):
        if (x,y) not in {start, goal} and rng.random() < density:
            obstacles.add((x,y))

path = astar(start, goal, obstacles)
grid = np.zeros((N,N), dtype=int)
for x,y in obstacles: grid[y,x] = -1
for x,y in path: grid[y,x] = 1
grid[start[1], start[0]] = 2
grid[goal[1], goal[0]] = 3

st.write("Legend: -1 obstacle, 0 free, 1 path, 2 start, 3 goal")
st.dataframe(pd.DataFrame(grid), use_container_width=True, height=560)
c1,c2,c3 = st.columns(3)
c1.metric("Path found", "Yes" if path else "No")
c2.metric("Path length", len(path)-1 if path else 0)
c3.metric("Obstacle cells", len(obstacles))
