import sys
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import public_api as a

class ApiTests(unittest.TestCase):
    def test_origins(self):
        self.assertEqual(a.origin("https://example.invalid/"),"https://example.invalid")
        for url in ("http://example.invalid","https://a:b@example.invalid","https://example.invalid/api","https://example.invalid?x=1","https://example.invalid/#x"):
            with self.subTest(url=url), self.assertRaises(ValueError): a.origin(url)
    def test_health(self):
        self.assertEqual(a.summarize("live",{"status":"ok"}),{"status":"ok"})
        self.assertEqual(a.summarize("ready",{"status":"ready"}),{"status":"ready"})
        with self.assertRaises(ValueError): a.summarize("ready",{"status":"not_ready"})
    def test_posts_summary_no_content(self):
        self.assertEqual(a.summarize("posts",{"posts":[{"title":"Example"}],"pagination":{"page":1}}),{"postsOnPage":1,"page":1})
    def test_invalid_envelope(self):
        for data in ([],{},{"posts":[],"pagination":{"page":True}},{"posts":[0]*6,"pagination":{"page":1}}):
            with self.assertRaises(ValueError): a.summarize("posts",data)
    def test_no_redirect(self):
        self.assertIsNone(a.NoRedirect().redirect_request(None,None,302,"",{},"https://other.invalid"))
    def test_fetch_uses_read_only_public_route(self):
        response=MagicMock(status=200)
        response.headers.get_content_type.return_value="application/json"
        response.read.return_value=b'{"posts":[],"pagination":{"page":1}}'
        with patch.object(a,"build_opener") as builder:
            opener=builder.return_value
            opener.open.return_value.__enter__.return_value=response
            self.assertEqual(a.fetch("https://example.invalid","posts","ar"),{"postsOnPage":0,"page":1})
            request=opener.open.call_args.args[0]
            self.assertEqual(request.get_method(),"GET")
            self.assertEqual(request.full_url,"https://example.invalid/api/content/v1/posts?page=1&limit=5&locale=ar")
            self.assertNotIn("Authorization",request.headers)
    def test_response_limits(self):
        response=MagicMock(status=200)
        response.headers.get_content_type.return_value="application/json"
        response.read.return_value=b"x"*(a.MAX_RESPONSE+1)
        with patch.object(a,"build_opener") as builder:
            builder.return_value.open.return_value.__enter__.return_value=response
            with self.assertRaisesRegex(ValueError,"too large"): a.fetch("https://example.invalid","live","en")

if __name__ == "__main__": unittest.main()
