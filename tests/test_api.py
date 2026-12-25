import json
import unittest
from unittest.mock import patch
from ask import ask


class LocalChat(unittest.TestCase):
    @patch('ask.http.client.HTTPConnection')
    def test_chat(self, connect):
        client = connect.return_value
        reply = client.getresponse.return_value
        reply.status = 200
        reply.read.return_value = b'{"response":"OK"}'
        self.assertEqual(ask('你好'), 'OK')
        connect.assert_called_once_with('127.0.0.1', 11434, timeout=180)
        method, path, body, _ = client.request.call_args.args
        self.assertEqual((method, path), ('POST', '/api/generate'))
        self.assertEqual(json.loads(body), dict(model='my-tw', prompt='你好', stream=False))
        client.close.assert_called_once()

    @patch('ask.http.client.HTTPConnection')
    def test_missing_model(self, connect):
        connect.return_value.getresponse.return_value.status = 404
        self.assertIn('ollama create', ask('你好'))
