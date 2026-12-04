# Autonomous Cloud Management for Retail Systems

A simulation of a retail system whose cloud servers manage themselves.
No cloud account or external libraries needed (Python 3.8+).

## Features
- Simulated retail traffic: daily cycle, noise, flash sales
- Load prediction using a linear trend
- Auto-scaling: fast scale up, slow scale down
- Self-healing: crashed servers are replaced
- Cost and availability tracking, console dashboard, CSV export

## Run
    python main.py                    # live demo
    python main.py --fast --seed 7    # instant, repeatable
    python main.py --fast --csv results.csv
    python -m unittest                # tests

## Architecture
    Traffic -> Monitor -> Self-heal -> Predict -> Auto-scale -> Report

| File | Role |
|---|---|
| config.py | settings |
| simulator.py | traffic and servers |
| predictor.py | load forecast |
| autoscaler.py | scaling rules |
| cloud_manager.py | control loop |
| main.py | dashboard |
| test_project.py | tests |

## Future work
Real cloud APIs (AWS/Azure), ML forecasting, web dashboard, alerts.
