"""Prepare the persistent production database; Vercel runs collectstatic itself."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cinema_project.settings')

import django

django.setup()

from django.conf import settings
from django.core.management import call_command

call_command('check', deploy=True, fail_level='ERROR')
if os.getenv('VERCEL_ENV') == 'production':
    call_command('migrate', interactive=False)
    if settings.DEMO_MODE:
        from cinema.models import Movie

        if not Movie.objects.exists():
            # Public deployments never create accounts with published demo passwords.
            call_command('seed_demo', public=True)
    call_command('ensure_admin')
