import numpy as np

def compute_loss(failed_adj):
    return np.sum(failed_adj == 0) / (failed_adj.size)

def path_stretch(base_cost, new_cost):
    return new_cost / (base_cost + 1e-9)

def convergence_time(loss_history):
    for i, v in enumerate(loss_history):
        if v < 0.1:
            return i
    return len(loss_history)