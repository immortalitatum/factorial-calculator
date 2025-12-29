#!/usr/bin/env python3
import argparse
from pathlib import Path

def factorial(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be non-negative integer")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def main():
    parser = argparse.ArgumentParser(description="Factorial calculator")
    parser.add_argument("n", type=int, nargs="?", default=5, help="Number to calculate factorial")
    parser.add_argument("--test", action="store_true", help="Run tests")
    args = parser.parse_args()
    
    if args.test:
        import subprocess
        subprocess.run(["python3", "-m", "pytest", "test_factorial.py", "-v"])
    else:
        print(f"{args.n}! = {factorial(args.n)}")

if __name__ == "__main__":
    main()
