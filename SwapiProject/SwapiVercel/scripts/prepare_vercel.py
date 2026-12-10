"""Build-time database setup; never run migrations in a request handler."""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
load_dotenv(ROOT / ".env")
os.chdir(ROOT)

def main():
    target = os.environ.get("VERCEL_ENV", "")
    if target == "preview" and os.environ.get("SWAPI_SETUP_PREVIEW_DB") != "1":
        print("Skipping preview database setup. Use an isolated, initialized database.")
        return

    # Only this build process uses the direct connection, not the web function.
    if direct_url := os.environ.get("DATABASE_URL_UNPOOLED"):
        os.environ["DATABASE_URL"] = direct_url
    if os.environ.get("VERCEL") == "1" and not os.environ.get("DATABASE_URL"):
        raise SystemExit("Connect PostgreSQL (Neon) and set DATABASE_URL before deploying.")

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    import django
    django.setup()
    from django.core.management import call_command
    from django.db import connection

    def initialize():
        call_command("check")
        call_command("migrate", interactive=False)
        call_command("import_swapi", "--if-empty")
        if target != "preview":
            username = os.environ.get("DJANGO_SUPERUSER_USERNAME")
            password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
            if username and password:
                from django.contrib.auth import get_user_model
                User = get_user_model()
                if not User.objects.filter(username=username).exists():
                    User.objects.create_superuser(
                        username, os.environ.get("DJANGO_SUPERUSER_EMAIL", ""), password
                    )
                    print("Superuser created.")

    # Serialize concurrent production builds when a direct Postgres URL is available.
    if connection.vendor == "postgresql" and os.environ.get("DATABASE_URL_UNPOOLED"):
        import psycopg
        with psycopg.connect(os.environ["DATABASE_URL_UNPOOLED"], autocommit=True) as lock:
            with lock.cursor() as cursor:
                cursor.execute("SET statement_timeout = '120s'")
                cursor.execute("SELECT pg_advisory_lock(780040122)")
            initialize()
    else:
        initialize()

if __name__ == "__main__":
    main()
