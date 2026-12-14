import json
import unittest
from unittest.mock import patch

from app import app, release


class VoteTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_voting_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Cats", response.data)
        self.assertIn(b"Dogs", response.data)
        self.assertIn(release.encode(), response.data)

    def test_health_displays_release(self):
        response = self.client.get("/healthz")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "ready", "version": release})

    @patch("app.get_redis")
    def test_vote_writes_to_redis_queue(self, redis):
        response = self.client.post("/", data={"vote": "a"})
        self.assertEqual(response.status_code, 200)
        redis.return_value.rpush.assert_called_once()
        key, payload = redis.return_value.rpush.call_args.args
        self.assertEqual(key, "votes")
        self.assertEqual(json.loads(payload)["vote"], "a")


if __name__ == "__main__":
    unittest.main()
