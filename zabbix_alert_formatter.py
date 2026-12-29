#!/usr/bin/env python3
"""Format Zabbix event JSON for plain-text or HTML notifications."""
import argparse
import html
import json
import sys

FIELDS = (("host", "Host"), ("severity", "Severity"), ("status", "Status"),
          ("time", "Time"), ("event_id", "Event ID"), ("url", "URL"))

def format_alert(event, output_format="text"):
    if not isinstance(event, dict):
        raise ValueError("event must be a JSON object")
    if output_format not in ("text", "html"):
        raise ValueError("unsupported output format")
    escape = html.escape if output_format == "html" else lambda value: value
    title = str(event.get("title") or "Zabbix alert").strip()
    lines = [escape(title)]
    for key, label in FIELDS:
        value = event.get(key)
        if value is not None and str(value).strip():
            lines.append(f"{label}: {escape(str(value).strip())}")
    if event.get("description"):
        lines.extend(("", escape(str(event["description"]).strip())))
    return ("<br>\n" if output_format == "html" else "\n").join(lines)

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="-", help="JSON input file, or - for stdin")
    parser.add_argument("--format", choices=("text", "html"), default="text")
    parser.add_argument("--zabbix", nargs=7, metavar=("TITLE", "HOST", "SEVERITY", "STATUS", "TIME", "EVENT_ID", "DESCRIPTION"), help="format seven values supplied as Zabbix media script parameters")
    args = parser.parse_args(argv)
    try:
        if args.zabbix is not None:
            if args.file != "-":
                parser.error("file cannot be combined with --zabbix")
            event = dict(zip(("title", "host", "severity", "status", "time", "event_id", "description"), args.zabbix))
        elif args.file == "-":
            event = json.load(sys.stdin)
        else:
            with open(args.file, encoding="utf-8") as source:
                event = json.load(source)
        print(format_alert(event, args.format))
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
