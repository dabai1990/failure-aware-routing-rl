import numpy as np
import random

class QRouting:
    def __init__(self, n, lr=0.1, gamma=0.9, eps=0.2):
        self.n = n
        self.q = np.zeros((n,n))
        self.lr = lr
        self.gamma = gamma
        self.eps = eps

    def choose_action(self, state):
        if random.random() < self.eps:
            return random.randint(0, self.n-1)
        return np.argmax(self.q[state])

    def update(self, s, a, r, s2):
        best = np.max(self.q[s2])
        self.q[s][a] += self.lr * (r + self.gamma * best - self.q[s][a])