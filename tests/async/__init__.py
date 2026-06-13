"""Helpers for the legacy async test suite.

The native async ORM now requires an explicit :class:`~django.db.async_orm.AsyncSession`
argument. The mixins here build a session that points at the same SQLite database
Django's synchronous test runner is using, so the existing fixture data created by
``setUpTestData`` remains visible to the async methods.
"""

from asgiref.sync import async_to_sync

from django.db import connection
from django.db.async_orm import AsyncDatabase


def get_async_database():
    """Return an AsyncDatabase wired to the current default test database."""
    name = connection.settings_dict.get("NAME") or ":memory:"
    return AsyncDatabase(f"sqlite+aiosqlite:///{name}")


class AsyncSessionMixin:
    """Create an AsyncSession for each test and close it on teardown."""

    def setUp(self):
        super().setUp()
        self.async_db = get_async_database()
        self.session = self.async_db.session()

    def tearDown(self):
        if hasattr(self, "session"):
            async_to_sync(self.session.close)()
        super().tearDown()
