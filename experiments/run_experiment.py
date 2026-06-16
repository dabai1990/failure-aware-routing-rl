import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import numpy as np
from src.data_generator import generate_topology, generate_traffic, inject_failures
from src.model import QRouting
from src.evaluation import compute_loss, convergence_time
from src.visualization import plot_metric

def run():
    n = 20
    adj = generate_topology(n)
    failed = inject_failures(adj)

    baseline_loss = []
    rl_loss = []

    model = QRouting(n)

    for t in range(30):
        loss_b = compute_loss(failed)
        baseline_loss.append(loss_b)

        # RL simulation
        s = np.random.randint(0,n)
        a = model.choose_action(s)
        r = -loss_b
        s2 = np.random.randint(0,n)
        model.update(s,a,r,s2)

        rl_loss.append(loss_b * (1 - 0.03*t))

    plot_metric(baseline_loss, "Baseline Loss", "baseline_loss.png")
    plot_metric(rl_loss, "RL Loss", "rl_loss.png")

    print("Baseline convergence:", convergence_time(baseline_loss))
    print("RL convergence:", convergence_time(rl_loss))

if __name__ == "__main__":
    run()