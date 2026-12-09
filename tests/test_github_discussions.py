import json
import unittest

from plugin_bridge.github_discussions import GitHubDiscussionsClient, GitHubGraphQLError


class FakeResponse:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def read(self, limit=-1):
        return self.payload[:limit]


class GitHubDiscussionsTests(unittest.TestCase):
    def test_requires_token(self):
        with self.assertRaises(ValueError):
            GitHubDiscussionsClient("")

    def test_healthcheck(self):
        client = GitHubDiscussionsClient(
            "test-token",
            opener=lambda request, timeout: FakeResponse(
                {"data": {"viewer": {"login": "octocat"}}}))
        self.assertTrue(client.healthcheck())

    def test_list_categories_preserves_disabled_state(self):
        client = GitHubDiscussionsClient(
            "test-token",
            opener=lambda request, timeout: FakeResponse({"data": {"repository": {
                "id": "R_1", "name": "sample", "hasDiscussionsEnabled": False,
                "discussionCategories": {"nodes": [],
                    "pageInfo": {"hasNextPage": False}, "totalCount": 0}}}}))
        result = client.list_categories("owner", "sample")
        self.assertFalse(result["discussions_enabled"])

    def test_list_all_discussions_paginates_and_marks_truncation(self):
        responses = [
            {"data": {"repository": {"id": "R_1", "name": "sample",
             "hasDiscussionsEnabled": True, "discussions": {
                 "nodes": [{"number": 1}],
                 "pageInfo": {"hasNextPage": True, "endCursor": "cursor-1"}}}}},
            {"data": {"repository": {"id": "R_1", "name": "sample",
             "hasDiscussionsEnabled": True, "discussions": {
                 "nodes": [{"number": 2}],
                 "pageInfo": {"hasNextPage": True, "endCursor": "cursor-2"}}}}},
        ]
        def opener(request, timeout):
            return FakeResponse(responses.pop(0))
        client = GitHubDiscussionsClient("test-token", opener=opener)
        result = client.list_all_discussions("owner", "sample", max_pages=2)
        self.assertEqual([x["number"] for x in result["items"]], [1, 2])
        self.assertTrue(result["truncated"])
        self.assertEqual(result["pages_read"], 2)

    def test_graphql_errors_fail_closed(self):
        client = GitHubDiscussionsClient(
            "test-token",
            opener=lambda request, timeout: FakeResponse(
                {"errors": [{"message": "Resource not accessible by integration"}]}))
        with self.assertRaises(GitHubGraphQLError):
            client.healthcheck()


if __name__ == "__main__":
    unittest.main()
