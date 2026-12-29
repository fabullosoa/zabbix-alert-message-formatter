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
    def test_html_escapes_untrusted_values(self):
        result = format_alert({"title": "<script>", "host": "a&b", "description": '"x"'}, 'html')
        self.assertEqual(result, '&lt;script&gt;<br>\nHost: a&amp;b<br>\n<br>\n&quot;x&quot;')
    def test_zabbix_parameters_preserve_spaces(self):
        out = io.StringIO()
        with redirect_stdout(out):
            result = main(['--zabbix', 'Disk full', 'server 1', 'High', 'PROBLEM', '12:30', '42', 'Disk 100%'])
        self.assertEqual(result, 0)
        self.assertIn('Host: server 1\nSeverity: High', out.getvalue())
        self.assertIn('Disk 100%', out.getvalue())

if __name__ == '__main__':
    unittest.main()
