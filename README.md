# Zabbix Alert Message Formatter

A small, dependency-free Python CLI and library that turns a JSON event into a readable plain-text notification. It formats data only. It does not connect to Zabbix or send messages.

## Requirements

Python 3.8 or newer.

## Usage

```sh
printf '%s\n' '{"title":"High CPU","host":"server-1","severity":"High","status":"PROBLEM","event_id":123}' | python3 zabbix_alert_formatter.py
python3 zabbix_alert_formatter.py event.json
```

The input must be a JSON object. Supported fields are `title`, `host`, `severity`, `status`, `time`, `event_id`, `url`, and `description`. Missing fields are omitted. The default title is `Zabbix alert`. Invalid JSON, a non-object input, or an unreadable file produces an error on stderr and a nonzero exit code. Input is treated as plain text, so escape it separately if embedding in HTML or another markup format.

To use Zabbix data, configure your integration to construct this JSON object from the appropriate event macros. This project does not provide a Zabbix media type or WhatsApp integration.

## Library

```python
from zabbix_alert_formatter import format_alert
print(format_alert({"title": "Disk full", "host": "server-1"}))
```

## Tests

```sh
python3 -m unittest -v
```

Licensed under the MIT License.
