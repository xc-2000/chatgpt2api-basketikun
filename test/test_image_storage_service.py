from __future__ import annotations

import base64
import unittest

from services.protocol import conversation


class ImageUrlTests(unittest.TestCase):
    def test_save_image_bytes_returns_data_url(self):
        url = conversation.save_image_bytes(b"\x89PNG\r\n\x1a\n")
        self.assertTrue(url.startswith("data:image/png;base64,"))

    def test_format_image_result_returns_url_without_storage(self):
        result = conversation.format_image_result(
            [{"b64_json": base64.b64encode(b"\x89PNG\r\n\x1a\n").decode("ascii")}],
            prompt="cat",
            response_format="b64_json",
        )
        self.assertEqual(len(result["data"]), 1)
        self.assertTrue(result["data"][0]["url"].startswith("data:image/png;base64,"))


if __name__ == "__main__":
    unittest.main()
