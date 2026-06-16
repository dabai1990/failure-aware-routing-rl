# Failure-Aware Routing Optimization via Reinforcement Learning

## Project Overview
This project simulates data center network routing under link failure scenarios and compares:
- ECMP (baseline shortest-path routing)
- Q-learning based adaptive routing (proposed)

## Research Problem
How to improve routing convergence and reduce packet loss when network failures occur in data center topologies.

## Why it matters
Data center networks must maintain low-latency communication under failures. Poor routing convergence leads to congestion and service degradation.

## Repository Structure
- src/: core algorithms
- experiments/: run experiments
- docs/: methodology and analysis
- tests/: basic tests

## Installation
```bash
pip install -r requirements.txt
```

## Quick Start
```bash
python experiments/run_experiment.py
```

## Output
- convergence_time.png
- loss_rate.png
- path_stretch.png

## Disclaimer
This is a research prototype for simulation and educational purposes.