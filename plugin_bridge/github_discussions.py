"""Read-only GitHub Discussions GraphQL client for the EKADONIS bridge.

This module intentionally exposes no create/edit/delete/comment methods.
A separate, reviewed write adapter and explicit approval are required.
"""
from __future__ import annotations

import json
import os
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

GRAPHQL_URL = "https://api.github.com/graphql"


class GitHubGraphQLError(RuntimeError):
    """A bounded, non-secret GitHub GraphQL/API failure."""


class GitHubDiscussionsClient:
    def __init__(self, token: str, endpoint: str = GRAPHQL_URL,
                 timeout: float = 15.0, opener: Callable[..., Any] | None = None) -> None:
        if not isinstance(token, str) or not token.strip():
            raise ValueError("GitHub token is required")
        if not endpoint.startswith("https://"):
            raise ValueError("GraphQL endpoint must use HTTPS")
        self._token = token.strip()
        self.endpoint = endpoint
        self.timeout = timeout
        self._opener = opener or urlopen

    def _graphql(self, query: str, variables: dict[str, Any]) -> dict[str, Any]:
        body = json.dumps({"query": query, "variables": variables}).encode("utf-8")
        request = Request(self.endpoint, data=body, headers={
            "Authorization": "Bearer " + self._token,
            "Accept": "application/vnd.github+json",
            "Content-Type": "application/json",
            "User-Agent": "EKADONIS-Universal-Plugin-Bridge",
        }, method="POST")
        try:
            with self._opener(request, timeout=self.timeout) as response:
                raw = response.read(2_000_001)
        except HTTPError as exc:
            detail = exc.read(2048).decode("utf-8", errors="replace")
            raise GitHubGraphQLError(
                f"GitHub GraphQL HTTP {exc.code}: {detail[:500]}"
            ) from None
        except URLError as exc:
            raise GitHubGraphQLError(
                f"GitHub GraphQL transport error: {str(exc.reason)[:200]}"
            ) from None
        if len(raw) > 2_000_000:
            raise GitHubGraphQLError("GitHub GraphQL response exceeded 2 MB")
        try:
            result = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise GitHubGraphQLError("GitHub GraphQL returned invalid JSON") from exc
        errors = result.get("errors") or []
        if errors:
            messages = [str(item.get("message", "GraphQL error"))[:200]
                        for item in errors[:5]]
            raise GitHubGraphQLError("; ".join(messages))
        data = result.get("data")
        if not isinstance(data, dict):
            raise GitHubGraphQLError("GitHub GraphQL response has no data object")
        return data

    def healthcheck(self) -> bool:
        data = self._graphql("query { viewer { login } }", {})
        return bool((data.get("viewer") or {}).get("login"))

    def list_categories(self, owner: str, repo: str, first: int = 25,
                        after: str | None = None) -> dict[str, Any]:
        self._validate_repo(owner, repo)
        first = self._page_size(first, 25)
        query = """
        query($owner:String!, $name:String!, $first:Int!, $after:String) {
          repository(owner:$owner, name:$name) {
            id name hasDiscussionsEnabled
            discussionCategories(first:$first, after:$after) {
              nodes { id name slug description isAnswerable }
              pageInfo { hasNextPage endCursor }
              totalCount
            }
          }
        }
        """
        data = self._graphql(query, {
            "owner": owner, "name": repo, "first": first, "after": after
        })
        repository = data.get("repository")
        if repository is None:
            raise GitHubGraphQLError("Repository is unavailable or not authorized")
        return {
            "repository_id": repository.get("id"),
            "repository": repository.get("name"),
            "discussions_enabled": bool(repository.get("hasDiscussionsEnabled")),
            "categories": repository.get("discussionCategories", {}),
        }

    def list_discussions(self, owner: str, repo: str, first: int = 50,
                         after: str | None = None, category_id: str | None = None,
                         answered: bool | None = None) -> dict[str, Any]:
        self._validate_repo(owner, repo)
        first = self._page_size(first, 100)
        query = """
        query($owner:String!, $name:String!, $first:Int!, $after:String,
              $categoryId:ID, $answered:Boolean) {
          repository(owner:$owner, name:$name) {
            id name hasDiscussionsEnabled
            discussions(first:$first, after:$after, categoryId:$categoryId,
                        answered:$answered,
                        orderBy:{field:UPDATED_AT, direction:DESC}) {
              nodes {
                id number title body url createdAt updatedAt isAnswered
                category { id name slug }
                author { login }
                comments(first:1) { totalCount }
              }
              pageInfo { hasNextPage endCursor }
              totalCount
            }
          }
        }
        """
        data = self._graphql(query, {
            "owner": owner, "name": repo, "first": first, "after": after,
            "categoryId": category_id, "answered": answered,
        })
        repository = data.get("repository")
        if repository is None:
            raise GitHubGraphQLError("Repository is unavailable or not authorized")
        connection = repository.get("discussions") or {}
        return {
            "repository_id": repository.get("id"),
            "repository": repository.get("name"),
            "discussions_enabled": bool(repository.get("hasDiscussionsEnabled")),
            "discussions": connection,
        }

    def list_all_discussions(self, owner: str, repo: str, page_size: int = 50,
                             max_pages: int = 20, category_id: str | None = None,
                             answered: bool | None = None) -> dict[str, Any]:
        page_size = self._page_size(page_size, 100)
        if not isinstance(max_pages, int) or not 1 <= max_pages <= 100:
            raise ValueError("max_pages must be between 1 and 100")
        all_items: list[dict[str, Any]] = []
        cursor: str | None = None
        enabled = False
        repository_id = None
        pages = 0
        has_next = False
        while pages < max_pages:
            page = self.list_discussions(
                owner, repo, first=page_size, after=cursor,
                category_id=category_id, answered=answered,
            )
            pages += 1
            enabled = page["discussions_enabled"]
            repository_id = page["repository_id"]
            connection = page["discussions"]
            all_items.extend(connection.get("nodes") or [])
            page_info = connection.get("pageInfo") or {}
            has_next = bool(page_info.get("hasNextPage"))
            cursor = page_info.get("endCursor")
            if not enabled or not has_next or not cursor:
                has_next = False
                break
        return {
            "repository_id": repository_id, "repository": repo,
            "discussions_enabled": enabled, "items": all_items,
            "pages_read": pages, "truncated": has_next,
        }

    @staticmethod
    def _validate_repo(owner: str, repo: str) -> None:
        for label, value in (("owner", owner), ("repo", repo)):
            if not isinstance(value, str) or not value.strip() or "/" in value:
                raise ValueError(f"valid {label} is required")

    @staticmethod
    def _page_size(value: int, maximum: int) -> int:
        if not isinstance(value, int) or not 1 <= value <= maximum:
            raise ValueError(f"page size must be between 1 and {maximum}")
        return value


class GitHubDiscussionsAdapter:
    """Registry-compatible read-only adapter using an environment token."""

    def healthcheck(self) -> bool:
        token = os.getenv("EKADONIS_GITHUB_TOKEN")
        if not token:
            return False
        try:
            return GitHubDiscussionsClient(token).healthcheck()
        except Exception:
            return False

    def invoke(self, action: str, payload: dict[str, Any],
               token: str | None) -> dict[str, Any]:
        if not token:
            raise PermissionError("EKADONIS_GITHUB_TOKEN is not configured")
        client = GitHubDiscussionsClient(token)
        owner, repo = payload.get("owner"), payload.get("repo")
        if action == "categories.list":
            return client.list_categories(owner, repo, first=payload.get("first", 25),
                                          after=payload.get("after"))
        if action == "discussions.list":
            return client.list_discussions(
                owner, repo, first=payload.get("first", 50),
                after=payload.get("after"), category_id=payload.get("category_id"),
                answered=payload.get("answered"))
        if action == "discussions.list_all":
            return client.list_all_discussions(
                owner, repo, page_size=payload.get("page_size", 50),
                max_pages=payload.get("max_pages", 20),
                category_id=payload.get("category_id"), answered=payload.get("answered"))
        raise PermissionError("action is not supported by the read-only Discussions adapter")
