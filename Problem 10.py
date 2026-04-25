#10. Write a Python program to solve the Travelling Salesperson Problem using the branch and bound technique.

import sys

def tsp(graph):
    n = len(graph)
    visited = [False]*n
    visited[0] = True

    min_cost = sys.maxsize

    def dfs(pos, count, cost):
        nonlocal min_cost

        if count == n and graph[pos][0]:
            min_cost = min(min_cost, cost + graph[pos][0])
            return

        for i in range(n):
            if not visited[i] and graph[pos][i]:
                visited[i] = True
                dfs(i, count+1, cost + graph[pos][i])
                visited[i] = False

    dfs(0, 1, 0)
    return min_cost

graph = [
    [0,10,15,20],
    [10,0,35,25],
    [15,35,0,30],
    [20,25,30,0]
]

print("Minimum cost:", tsp(graph))