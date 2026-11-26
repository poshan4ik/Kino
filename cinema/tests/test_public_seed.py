import io

from django.core.management import call_command
from django.test import TestCase

from cinema.models import Booking, Hall, Movie, Session, User


class PublicSeedTests(TestCase):
    def test_public_seed_is_idempotent_and_never_creates_demo_accounts(self):
        output = io.StringIO()
        call_command('seed_demo', public=True, stdout=output)
        counts = (Movie.objects.count(), Hall.objects.count(), Session.objects.count())
        call_command('seed_demo', public=True, stdout=output)
        self.assertEqual(counts, (Movie.objects.count(), Hall.objects.count(), Session.objects.count()))
        self.assertGreater(counts[0], 0)
        self.assertGreater(counts[2], 0)
        self.assertFalse(User.objects.exists())
        self.assertFalse(Booking.objects.exists())
        self.assertNotIn('admin12345', output.getvalue())
