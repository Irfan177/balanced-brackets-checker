#!/usr/bin/env python3
"""Balanced brackets checker: one true/false verdict per input line.
Reads a UTF-8 text file given as argv[1], or stdin when no argument.
Only ( ) [ ] { } count; every other character is ignored.
"""
import sys

PAIRS = {")": "(", "]": "[", "}": "{"}
OPENERS = set(PAIRS.values())

def is_balanced(line: str) -> bool:
    stack = []
    for ch in line:
        if ch in OPENERS:
            stack.append(ch)
        elif ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack

def main() -> None:
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()
    out = ["true" if is_balanced(line) else "false" for line in text.splitlines()]
    if out:
        sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
