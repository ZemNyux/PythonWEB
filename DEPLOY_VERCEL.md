# Vercel deployment checklist

The Django project is the backend and is deployed from the repository root. The React dashboard is a separate Vite app in `react-client/` and should be deployed as a second Vercel project after the backend has a stable URL.

## Included in this repository

- Vercel's Django framework detection uses the root `manage.py` and `company_site.wsgi.application`; a routing `vercel.json` is not needed.
- `pyproject.toml` and `requirements.txt` include the production dependencies. `build.py` runs Django migrations through Vercel's build script.
- `company_site/settings.py` keeps SQLite for local development and uses `DATABASE_URL` on Vercel. Production refuses to start without `DJANGO_SECRET_KEY`, `DATABASE_URL`, and `BLOB_READ_WRITE_TOKEN`.
- Registration and sessions use Django's database, so they persist between function invocations.
- Static assets are collected by Vercel. Project images use the Vercel Blob storage backend in production and local `media/` storage in development.
- `.vercelignore` keeps local databases, screenshots, and the local media folder out of the Django deployment bundle. The React app remains in the repository so it can be selected as the root of its own Vercel project.

## Deploy the Django backend

1. Import `ZemNyux/PythonWEB` into Vercel. Keep the Root Directory at `.` so Vercel finds `manage.py`.
2. Add a PostgreSQL database through the Vercel Marketplace (Neon is one option). Make sure the project has `DATABASE_URL` set in both Production and Preview. Use separate databases or Neon branches for Preview and Production.
3. Create a **public** Vercel Blob store for project images. Enable its read/write token for the environments you will deploy and make sure `BLOB_READ_WRITE_TOKEN` is available to the project.
4. Add `DJANGO_SECRET_KEY` as a sensitive environment variable in Vercel. Generate a value locally with:

   ```bash
   uv run python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

5. Set `DJANGO_DEBUG=0` for Production and Preview. Optionally add `DJANGO_ALLOWED_HOSTS` or `DJANGO_CSRF_TRUSTED_ORIGINS` for a custom domain; the default production settings already allow Vercel hosts.
6. Deploy. The configured build script applies database migrations; Vercel collects and serves Django static files through its CDN.
7. After linking this checkout with `vercel link`, create the Django admin account in the production database:

   ```bash
   VERCEL=1 vercel env run -e production -- uv run python manage.py createsuperuser
   ```

   Open `https://<backend-domain>/admin/` to sign in.

## Deploy the React dashboard

1. Create a second Vercel project from the same GitHub repository and set **Root Directory** to `react-client`.
2. Set `VITE_API_URL` to `https://<backend-domain>/api/company/` in the React project's Production and Preview environments. Rebuild after setting it.
3. The backend permits Vercel HTTPS preview origins for the read-only company API. If you use a custom frontend domain, add it to `DJANGO_CORS_ALLOWED_ORIGINS` on the Django project, then redeploy the backend.

## Important notes

- The local `db.sqlite3` and local `media/` contents are not uploaded or copied to Vercel. The first production migrations create the schema and seed the project's sample company records; create the admin account with the command above.
- On Vercel, images are stored in the Blob store, not on the function filesystem. Local development keeps storing uploads in `media/projects/`.
- The frontend and backend are separate Vercel projects, so each gets its own URL and deployment history.
- Run `git pull origin master` to bring the deployment setup into an existing local clone.
