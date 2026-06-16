import numpy as np
import random

def generate_topology(n=20, p=0.2):
    adj = np.random.rand(n, n) < p
    np.fill_diagonal(adj, 0)
    return adj.astype(int)

def generate_traffic(n=20):
    return np.random.randint(1, 10, size=(n, n))

def inject_failures(adj, failure_rate=0.1):
    failed = adj.copy()
    n = len(adj)
    for _ in range(int(n * failure_rate)):
        i, j = random.randint(0,n-1), random.randint(0,n-1)
        failed[i][j] = 0
        failed[j][i] = 0
    return failed