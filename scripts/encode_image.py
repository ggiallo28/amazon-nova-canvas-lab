#!/usr/bin/env python3
import base64
import argparse

parser = argparse.ArgumentParser(description="Encode an image file to Base64")
parser.add_argument("input", help="Path to the image file")
parser.add_argument("output", help="File where the Base64 string will be saved")
args = parser.parse_args()

with open(args.input, "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")

with open(args.output, "w") as f:
    f.write(b64)

print(f"Base64 output saved to: {args.output}")
