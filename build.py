"""Run Django schema migrations as part of a Vercel deployment build."""

import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'company_site.settings')

from django.core.management import call_command


def main():
    call_command('migrate', interactive=False)


if __name__ == '__main__':
    main()
