#!/usr/bin/env python3
import base64
import argparse

parser = argparse.ArgumentParser(description="Decode a Base64 string to an image")
parser.add_argument("input", help="File containing the Base64 string")
parser.add_argument("output", help="Path for the decoded output image")
args = parser.parse_args()

with open(args.input, "r") as f:
    b64 = f.read().strip()

with open(args.output, "wb") as f:
    f.write(base64.b64decode(b64))

print(f"Decoded image saved to: {args.output}")
