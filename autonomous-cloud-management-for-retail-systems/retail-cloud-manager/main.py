"""Run the simulation with a live console dashboard."""
import argparse
import csv
import time

import config
from cloud_manager import CloudManager

HEADER = f"{'Tick':>4} {'Load':>5} {'Pred':>5} {'Srv':>7} {'CPU':>5} {'Drop':>5} {'Cost($)':>8}  Events"


def format_row(r):
    events = []
    if r["sale"]:
        events.append("FLASH SALE")
    if r["healed"]:
        events.append(f"healed {r['healed']}")
    if r["next_servers"] > r["servers"]:
        events.append("scale up")
    elif r["next_servers"] < r["servers"]:
        events.append("scale down")
    servers = f"{r['servers']}->{r['next_servers']}"
    return (f"{r['tick']:>4} {r['load']:>5} {r['predicted']:>5} {servers:>7} "
            f"{r['utilization']:>5.0%} {r['dropped']:>5} {r['cost']:>8.2f}  {', '.join(events)}")


def main():
    parser = argparse.ArgumentParser(description="Autonomous Cloud Management for Retail Systems")
    parser.add_argument("--ticks", type=int, default=48, help="simulated hours to run")
    parser.add_argument("--seed", type=int, help="fix randomness for repeatable demos")
    parser.add_argument("--fast", action="store_true", help="no delay between ticks")
    parser.add_argument("--csv", help="save results to this CSV file")
    args = parser.parse_args()

    manager = CloudManager(seed=args.seed)
    records = []
    print(HEADER)
    try:
        for _ in range(args.ticks):
            records.append(manager.step())
            print(format_row(records[-1]))
            if not args.fast:
                time.sleep(config.TICK_SECONDS)
    except KeyboardInterrupt:
        print("\nStopped by user.")

    print("\n--- Summary ---")
    print(f"Total requests : {manager.total_requests}")
    print(f"Dropped        : {manager.dropped_requests}")
    print(f"Availability   : {manager.availability():.2f}%")
    print(f"Total cost     : ${manager.total_cost:.2f}")

    if args.csv and records:
        with open(args.csv, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)
        print(f"Saved results to {args.csv}")


if __name__ == "__main__":
    main()
