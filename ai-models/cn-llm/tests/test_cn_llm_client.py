import io
import json
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import cn_llm_client as clc  # noqa: E402


class FakeResponse:
    def __init__(self, payload: bytes | list[bytes]):
        self._payload = payload
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
        return False

    def __iter__(self):
        assert isinstance(self._payload, list)
        return iter(self._payload)

    def read(self) -> bytes:
        assert isinstance(self._payload, bytes)
        return self._payload

    def close(self) -> None:
        self.closed = True


class CNLLMClientTest(unittest.TestCase):
    def setUp(self) -> None:
        self.client = clc.CNLLMClient(api_key="test-key")

    def test_chat_stream_raises_on_http_error(self) -> None:
        err = urllib.error.HTTPError(
            "https://api.aisa.one/v1/chat/completions",
            429,
            "Too Many Requests",
            {},
            io.BytesIO(b'{"error":{"code":"RATE_LIMIT","message":"slow down"}}'),
        )
        with patch("urllib.request.urlopen", side_effect=err):
            with self.assertRaises(clc.StreamRequestError) as ctx:
                list(self.client.chat_stream("qwen-max", [{"role": "user", "content": "hi"}]))
        self.assertEqual(ctx.exception.payload["error"]["code"], "RATE_LIMIT")

    def test_cli_stream_exits_nonzero_on_http_error(self) -> None:
        err = urllib.error.HTTPError(
            "https://api.aisa.one/v1/chat/completions",
            401,
            "Unauthorized",
            {},
            io.BytesIO(b'{"error":{"code":"UNAUTHORIZED","message":"bad key"}}'),
        )
        stdout = io.StringIO()
        with patch.dict("os.environ", {"AISA_API_KEY": "test-key"}), \
             patch("sys.argv", ["cn_llm_client.py", "chat", "--model", "qwen-max", "--message", "hi", "--stream"]), \
             patch("urllib.request.urlopen", side_effect=err), \
             patch("sys.stdout", stdout):
            with self.assertRaises(SystemExit) as ctx:
                clc.main()
        self.assertEqual(ctx.exception.code, 1)
        data = json.loads(stdout.getvalue())
        self.assertEqual(data["error"]["code"], "UNAUTHORIZED")

    def test_stream_closes_response_on_early_exit(self) -> None:
        resp = FakeResponse([
            b'data: {"choices":[{"delta":{"content":"hello"}}]}\n',
            b'data: [DONE]\n',
        ])
        with patch("urllib.request.urlopen", return_value=resp):
            gen = self.client.chat_stream("qwen-max", [{"role": "user", "content": "hi"}])
            self.assertEqual(next(gen), "hello")
            gen.close()
        self.assertTrue(resp.closed)

    def test_compare_models_handles_empty_choices(self) -> None:
        resp = FakeResponse(b'{"choices": [], "usage": {"total_tokens": 5}}')
        with patch("urllib.request.urlopen", return_value=resp):
            res = self.client.compare_models(["qwen-max"], "hi")
        self.assertTrue(res["qwen-max"]["success"])
        self.assertEqual(res["qwen-max"]["response"], "")
        self.assertTrue(resp.closed)


if __name__ == "__main__":
    unittest.main()
