#!/usr/bin/env python3
"""Format a Zabbix event JSON object as a readable notification."""
import argparse
import json
import sys

FIELDS = (("host", "Host"), ("severity", "Severity"), ("status", "Status"),
          ("time", "Time"), ("event_id", "Event ID"), ("url", "URL"))

def format_alert(event):
    if not isinstance(event, dict):
        raise ValueError("event must be a JSON object")
    title = str(event.get("title") or "Zabbix alert").strip()
    lines = [title]
    for key, label in FIELDS:
        value = event.get(key)
        if value is not None and str(value).strip():
            lines.append(f"{label}: {str(value).strip()}")
    if event.get("description"):
        lines.extend(("", str(event["description"]).strip()))
    return "\n".join(lines)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="JSON input file, or - for stdin")
    args = parser.parse_args(argv)
    try:
        if args.file == "-":
            event = json.load(sys.stdin)
        else:
            with open(args.file, encoding="utf-8") as source:
                event = json.load(source)
        print(format_alert(event))
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
