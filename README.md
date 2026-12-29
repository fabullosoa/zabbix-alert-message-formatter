# Zabbix Alert Message Formatter

Format Zabbix event data into consistent plain-text or escaped HTML messages. Useful for notification scripts that need readable problem and recovery details. This tool formats messages and writes them to standard output. Your existing integration is responsible for delivery.

## Requirements

Python 3.8 or newer. No external packages.

## Format a JSON event

```sh
printf '%s\n' '{"title":"High CPU","host":"server-1","severity":"High","status":"PROBLEM","event_id":123}' | python3 zabbix_alert_formatter.py
python3 zabbix_alert_formatter.py --format html event.json
```

Input must be a JSON object. Supported fields are `title`, `host`, `severity`, `status`, `time`, `event_id`, `url`, and `description`. Missing fields are omitted. The default title is `Zabbix alert`. Invalid JSON, a non-object input, and file errors return a nonzero exit code. HTML output escapes event values.

## Use Zabbix macro values in an existing script

Call the formatter from your notification script, passing each macro value as a separate argument. For example, with shell variables populated by your integration:

```sh
message=$(python3 /opt/zabbix-alert-message-formatter/zabbix_alert_formatter.py --zabbix \
  "$event_name" "$host_name" "$severity" "$status" "$event_time" "$event_id" "$description") || exit 1
# Pass "$message" to your existing notification sender.
```

Map the values to the Zabbix event macros appropriate to your action, such as `{EVENT.NAME}`, `{HOST.NAME}`, `{EVENT.SEVERITY}`, `{EVENT.STATUS}`, `{EVENT.TIME}`, `{EVENT.ID}` and `{EVENT.OPDATA}`. Configure separate problem and recovery messages as appropriate for your Zabbix version. Quote every shell argument, as shown. Do not put tokens in script arguments or event text. This tool does not itself provide a Zabbix media type, connect to Zabbix, or send messages.

## Library and tests

```python
from zabbix_alert_formatter import format_alert
print(format_alert({"title": "Disk full", "host": "server-1"}))
```

Run `python3 -m unittest -v`. Licensed under MIT.
