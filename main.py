"""CLI for Research Budget Planner. Mock/offline by default."""
import argparse
from research_budget_planner import run_demo

def main():
    ap=argparse.ArgumentParser(description="Research Budget Planner")
    ap.add_argument("--demo",action="store_true",help="run the offline mock demo (default)")
    ap.parse_args()
    print(run_demo())

if __name__=="__main__":
    main()
