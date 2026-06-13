from django.test import TransactionTestCase

from . import AsyncSessionMixin
from .models import SimpleModel


class AsyncModelOperationTest(AsyncSessionMixin, TransactionTestCase):
    available_apps = ["async"]

    def setUp(self):
        super().setUp()
        self.s1 = SimpleModel.objects.create(field=0)

    async def test_asave(self):
        self.s1.field = 10
        await self.s1.asave(self.session)
        refetched = await SimpleModel.objects.aget(self.session)
        self.assertEqual(refetched.field, 10)

    async def test_adelete(self):
        await self.s1.adelete(self.session)
        count = await SimpleModel.objects.acount(self.session)
        self.assertEqual(count, 0)

    async def test_arefresh_from_db(self):
        await SimpleModel.objects.filter(pk=self.s1.pk).aupdate(self.session, field=20)
        await self.s1.arefresh_from_db(self.session)
        self.assertEqual(self.s1.field, 20)

    async def test_arefresh_from_db_from_queryset(self):
        await SimpleModel.objects.filter(pk=self.s1.pk).aupdate(self.session, field=20)
        with self.assertRaises(SimpleModel.DoesNotExist):
            await self.s1.arefresh_from_db(
                self.session,
                from_queryset=SimpleModel.objects.filter(field=0),
            )
        await self.s1.arefresh_from_db(
            self.session,
            from_queryset=SimpleModel.objects.filter(field__gt=0),
        )
        self.assertEqual(self.s1.field, 20)
