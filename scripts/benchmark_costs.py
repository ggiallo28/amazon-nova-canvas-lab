#!/usr/bin/env python3
import argparse

COSTS = {
    "standard": 0.04,
    "premium": 0.08,
}


parser = argparse.ArgumentParser(
    description="Estimate Nova Canvas generation costs"
)
parser.add_argument("--quality", choices=["standard", "premium"], default="standard")
parser.add_argument("--count", type=int, required=True, help="Number of images")
args = parser.parse_args()

cost = COSTS[args.quality] * args.count

print(f"Quality: {args.quality}")
print(f"Images: {args.count}")
print(f"Estimated Cost: ${cost:.4f}")
