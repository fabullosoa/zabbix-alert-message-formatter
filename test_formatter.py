import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from zabbix_alert_formatter import format_alert, main

class FormatterTests(unittest.TestCase):
    def test_event_fields_and_unicode(self):
        self.assertEqual(format_alert({"title": "CPU alta", "host": "servidor", "severity": "High", "event_id": 0}), "CPU alta\nHost: servidor\nSeverity: High\nEvent ID: 0")
    def test_defaults_and_empty_fields(self):
        self.assertEqual(format_alert({"host": "", "status": None}), "Zabbix alert")
    def test_rejects_non_object(self):
        with self.assertRaises(ValueError):
            format_alert([])
    def test_stdin(self):
        output = io.StringIO()
        with patch('sys.stdin', io.StringIO('{"title":"Problem"}')), redirect_stdout(output):
            self.assertEqual(main([]), 0)
        self.assertEqual(output.getvalue(), 'Problem\n')
    def test_invalid_json(self):
        with patch('sys.stdin', io.StringIO('{')), redirect_stderr(io.StringIO()):
            self.assertEqual(main([]), 1)

if __name__ == '__main__':
    unittest.main()
