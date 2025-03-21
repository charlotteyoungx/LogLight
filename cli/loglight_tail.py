#!/usr/bin/env python3
import argparse
import json
import sys


COLORS = {
    "debug": "\x1b[2m",
    "info": "\x1b[0m",
    "warn": "\x1b[33m",
    "error": "\x1b[31m",
}
RESET = "\x1b[0m"


def _fmt(rec):
    level = rec.get("level", "info")
    color = COLORS.get(level, "\x1b[0m")
    base = f"{rec.get('ts','')} {level.upper():5} {rec.get('msg','')}"
    ctx = rec.get("ctx")
    if ctx:
        return f"{color}{base} {json.dumps(ctx, ensure_ascii=False)}{RESET}"
    return f"{color}{base}{RESET}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", nargs="?", default="-")
    args = p.parse_args()

    stream = sys.stdin if args.file == "-" else open(args.file, "r", encoding="utf-8")
    try:
        for line in stream:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                sys.stdout.write(line + "\n")
                continue
            sys.stdout.write(_fmt(rec) + "\n")
            sys.stdout.flush()
    finally:
        if stream is not sys.stdin:
            stream.close()


if __name__ == "__main__":
    main()

