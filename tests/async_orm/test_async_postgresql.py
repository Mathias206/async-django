"""Integration tests for the asyncpg PostgreSQL backend."""

import os
from datetime import datetime, timezone as dt_timezone

from django.db.async_orm import AsyncDatabase
from django.test import SimpleTestCase

from .models import Author


POSTGRESQL_URL = os.environ.get(
    "ASYNC_POSTGRESQL_TEST_DB", os.environ.get("ASYNC_POSTGRESQL_URL")
)


class AsyncPostgreSQLTests(SimpleTestCase):
    databases = {"default"}

    async def test_placeholder_conversion(self):
        """Smoke test for placeholder conversion; no DB required."""
        from django.db.async_orm.backends.postgresql import AsyncPostgreSQLBackend

        backend = AsyncPostgreSQLBackend("postgresql://localhost/test")
        converted = backend._convert_placeholders("SELECT * FROM t WHERE x = %s AND y = %s")
        self.assertEqual(converted, "SELECT * FROM t WHERE x = $1 AND y = $2")


if POSTGRESQL_URL:
    # Define the integration test class only when a Postgres URL is available.
    class AsyncPostgreSQLIntegrationTests(SimpleTestCase):
        databases = {"default"}
        async def asyncSetUp(self):
            self.db = AsyncDatabase(POSTGRESQL_URL)
            self.session = self.db.session()
            await self.session._ensure_connection()
            await self.session.execute("DROP TABLE IF EXISTS async_orm_book_tags CASCADE")
            await self.session.execute("DROP TABLE IF EXISTS async_orm_book CASCADE")
            await self.session.execute("DROP TABLE IF EXISTS async_orm_author CASCADE")
            await self.session.execute("DROP TABLE IF EXISTS async_orm_tag CASCADE")
            await self.session.execute(
                '''CREATE TABLE async_orm_author (
                    id serial PRIMARY KEY,
                    name varchar(200) NOT NULL,
                    email varchar(254) NOT NULL UNIQUE,
                    created_at timestamp with time zone NOT NULL
                )'''
            )

        async def asyncTearDown(self):
            await self.session.execute("DROP TABLE IF EXISTS async_orm_author CASCADE")
            await self.session.close()
            await self.db.close()

        async def test_async_session_roundtrip(self):
            await self.session.execute(
                "INSERT INTO async_orm_author (name, email, created_at) VALUES ($1, $2, $3)",
                ("Alice", "alice@example.com", datetime.now(dt_timezone.utc)),
            )
            result = await self.session.execute(
                "SELECT name FROM async_orm_author WHERE email = $1", ("alice@example.com",)
            )
            rows = await result.fetchall()
            self.assertEqual(rows, [("Alice",)])
