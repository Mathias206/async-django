"""Native async ORM tests ported from DORM."""

import os
import tempfile
from datetime import datetime

from django.db.async_orm import AsyncDatabase
from django.db.models.sql.constants import MULTI, ROW_COUNT
from django.db.models.sql.subqueries import DeleteQuery, InsertQuery, UpdateQuery
from django.db.models.query_utils import Q
from django.test import SimpleTestCase

from .models import Author, Book


def _db(path=":memory:"):
    return AsyncDatabase(f"sqlite+aiosqlite:///{path}")


async def _create_author_table(session):
    await session.execute(
        '''
        CREATE TABLE "async_orm_author" (
            "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
            "name" varchar(200) NOT NULL,
            "email" varchar(254) NOT NULL UNIQUE,
            "created_at" datetime NOT NULL
        )
        '''
    )


async def _create_book_table(session):
    await session.execute(
        '''
        CREATE TABLE "async_orm_book" (
            "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
            "title" varchar(200) NOT NULL,
            "author_id" bigint NOT NULL REFERENCES "async_orm_author" ("id"),
            "published" date NULL
        )
        '''
    )


async def _insert_author(session, name, email):
    result = await session.execute(
        '''INSERT INTO async_orm_author (name, email, created_at)
           VALUES (?, ?, ?)''',
        (name, email, datetime.utcnow().isoformat()),
    )
    return result.lastrowid


class AsyncSessionTests(SimpleTestCase):
    databases = {"default"}
    async def test_async_session_roundtrip(self):
        async with _db().session() as session:
            await session.execute("CREATE TABLE demo (id INTEGER PRIMARY KEY, name TEXT)")
            await session.execute("INSERT INTO demo (name) VALUES (?)", ("Alice",))
            result = await session.execute(
                "SELECT * FROM demo WHERE name = ?", ("Alice",)
            )
            row = await result.fetchone()
            self.assertEqual(row, (1, "Alice"))


class AsyncCompilerTests(SimpleTestCase):
    databases = {"default"}
    async def test_async_compiler_select(self):
        async with _db().session() as session:
            await _create_author_table(session)
            await _insert_author(session, "Alice", "alice@example.com")
            await _insert_author(session, "Bob", "bob@example.com")

            compiler = Author.objects.all().query.get_compiler(using="default")
            chunks = await compiler.execute_sql_async(MULTI, session=session)
            rows = list(compiler.results_iter(chunks))
            self.assertEqual(len(rows), 2)
            self.assertEqual({row[1] for row in rows}, {"Alice", "Bob"})

    async def test_async_compiler_insert_update_delete(self):
        async with _db().session() as session:
            await _create_author_table(session)

            query = InsertQuery(Author)
            obj = Author(name="Alice", email="alice@example.com")
            query.insert_values(Author._meta.local_concrete_fields[1:], [obj])
            compiler = query.get_compiler(using="default")
            rows = await compiler.execute_sql_async(
                returning_fields=[Author._meta.pk], session=session
            )
            self.assertEqual(len(rows), 1)
            pk = rows[0][0]
            self.assertEqual(pk, 1)

            query = UpdateQuery(Author)
            query.add_update_values({"name": "Alicia"})
            query.add_q(Q(pk=pk))
            compiler = query.get_compiler(using="default")
            updated = await compiler.execute_sql_async(ROW_COUNT, session=session)
            self.assertEqual(updated, 1)

            query = DeleteQuery(Author)
            query.add_q(Q(pk=pk))
            compiler = query.get_compiler(using="default")
            deleted = await compiler.execute_sql_async(ROW_COUNT, session=session)
            self.assertEqual(deleted, 1)


class AsyncQuerySetTests(SimpleTestCase):
    databases = {"default"}
    async def test_async_queryset_get(self):
        async with _db().session() as session:
            await _create_author_table(session)
            pk = await _insert_author(session, "Alice", "alice@example.com")

            author = await Author.objects.aget(session, pk=pk)
            self.assertEqual(author.name, "Alice")

            with self.assertRaises(Author.DoesNotExist):
                await Author.objects.aget(session, pk=999)

    async def test_async_queryset_first_last_all(self):
        async with _db().session() as session:
            await _create_author_table(session)
            await _insert_author(session, "Alice", "alice@example.com")
            await _insert_author(session, "Bob", "bob@example.com")
            await _insert_author(session, "Carol", "carol@example.com")

            first = await Author.objects.afirst(session)
            self.assertEqual(first.name, "Alice")

            last = await Author.objects.alast(session)
            self.assertEqual(last.name, "Carol")

            names = [a.name async for a in Author.objects.aall(session)]
            self.assertEqual(names, ["Alice", "Bob", "Carol"])

            filtered = [
                a.name async for a in Author.objects.filter(name__startswith="A").aall(session)
            ]
            self.assertEqual(filtered, ["Alice"])

    async def test_async_queryset_count_exists(self):
        async with _db().session() as session:
            await _create_author_table(session)
            await _insert_author(session, "Alice", "alice@example.com")
            await _insert_author(session, "Bob", "bob@example.com")

            self.assertEqual(await Author.objects.acount(session), 2)
            self.assertIs(await Author.objects.filter(name="Alice").aexists(session), True)
            self.assertIs(await Author.objects.filter(name="Zoe").aexists(session), False)

    async def test_async_queryset_create(self):
        async with _db().session() as session:
            await _create_author_table(session)

            author = await Author.objects.acreate(session, name="Alice", email="alice@example.com")
            self.assertEqual(author.pk, 1)
            self.assertEqual(author.name, "Alice")

            fetched = await Author.objects.aget(session, pk=author.pk)
            self.assertEqual(fetched.name, "Alice")

    async def test_async_queryset_update_delete(self):
        async with _db().session() as session:
            await _create_author_table(session)
            await _create_book_table(session)
            author = await Author.objects.acreate(session, name="Alice", email="alice@example.com")

            updated = await Author.objects.filter(pk=author.pk).aupdate(session, name="Alicia")
            self.assertEqual(updated, 1)

            await author.arefresh_from_db(session)
            self.assertEqual(author.name, "Alicia")

            deleted, _ = await Author.objects.filter(pk=author.pk).adelete(session)
            self.assertEqual(deleted, 1)
            self.assertEqual(await Author.objects.acount(session), 0)


class AsyncTransactionTests(SimpleTestCase):
    databases = {"default"}

    async def test_async_session_atomic_commit(self):
        with tempfile.NamedTemporaryFile(suffix=".sqlite3", delete=False) as tmp:
            path = tmp.name
        try:
            db = _db(path)
            async with db.session() as session:
                await _create_author_table(session)
                async with session.atomic():
                    await Author.objects.acreate(session, name="Alice", email="alice@example.com")

            # New session sees committed row because we used a file-backed DB.
            async with db.session() as session:
                self.assertEqual(await Author.objects.acount(session), 1)
        finally:
            os.unlink(path)

    async def test_async_session_atomic_rollback(self):
        with tempfile.NamedTemporaryFile(suffix=".sqlite3", delete=False) as tmp:
            path = tmp.name
        try:
            db = _db(path)
            async with db.session() as session:
                await _create_author_table(session)
                try:
                    async with session.atomic():
                        await Author.objects.acreate(session, name="Alice", email="alice@example.com")
                        raise RuntimeError("rollback")
                except RuntimeError:
                    pass

            async with db.session() as session:
                self.assertEqual(await Author.objects.acount(session), 0)
        finally:
            os.unlink(path)

    async def test_async_session_nested_savepoint(self):
        with tempfile.NamedTemporaryFile(suffix=".sqlite3", delete=False) as tmp:
            path = tmp.name
        try:
            db = _db(path)
            async with db.session() as session:
                await _create_author_table(session)
                async with session.atomic():
                    await Author.objects.acreate(session, name="Alice", email="alice@example.com")
                    try:
                        async with session.atomic():
                            await Author.objects.acreate(session, name="Bob", email="bob@example.com")
                            raise RuntimeError("rollback inner")
                    except RuntimeError:
                        pass

            async with db.session() as session:
                self.assertEqual(await Author.objects.acount(session), 1)
        finally:
            os.unlink(path)
