import numpy as np

def shortest_path(adj, src):
    n = len(adj)
    dist = [1e9]*n
    dist[src]=0
    visited=set()

    for _ in range(n):
        u = -1
        for i in range(n):
            if i not in visited and (u==-1 or dist[i]<dist[u]):
                u=i
        if u==-1:
            break
        visited.add(u)

        for v in range(n):
            if adj[u][v]:
                dist[v]=min(dist[v], dist[u]+1)

    return dist