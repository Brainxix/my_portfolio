# Manage projects from the Django admin (Supabase + Cloudinary)

Projects now come from the database instead of being hard-coded in `projects.html`.
You add, edit, hide, reorder and delete them at `/admin/` → **Projects**.

- **Supabase** stores the project text (title, description, tags, links, order).
- **Cloudinary** stores the images. Render's disk is wiped on every deploy, so images can't live there.

Locally, with no environment variables set, it falls back to SQLite and a `media/` folder, so development works as before.

---

## 1. Supabase: get the database URL
1. Create a project at supabase.com (save the database password).
2. Click **Connect** (top bar) → **Session pooler** → copy the URI. It looks like
   `postgresql://postgres.xxxx:[YOUR-PASSWORD]@aws-0-xx.pooler.supabase.com:5432/postgres`
   - Use the **Session pooler**, not "Direct connection". Direct connection is IPv6-only and Render can't reach it.
3. Put your real password in place of `[YOUR-PASSWORD]` and add `?sslmode=require` at the end.

## 2. Cloudinary: get the API URL
1. Sign up free at cloudinary.com.
2. Dashboard → **API Keys** → copy the **API environment variable**:
   `cloudinary://123456789:abcDEF...@your-cloud-name`

## 3. Render: add the environment variables
Your service → **Environment** → add:

| Key | Value |
|---|---|
| `DATABASE_URL` | the Supabase URI from step 1 |
| `CLOUDINARY_URL` | the Cloudinary value from step 2 (without the `CLOUDINARY_URL=` prefix) |

Then set **Build Command** (Settings → Build & Deploy) to:
```
pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate
```

## 4. After the deploy finishes, one-time setup
Render → your service → **Shell** (if your plan has no Shell, run these on your laptop with the same two variables in your `.env`):
```
python manage.py createsuperuser
python manage.py seed_projects
```
`seed_projects` copies your 4 current projects and their images into Supabase and Cloudinary. It's safe to run twice (it skips existing titles).

## 5. Using it
Go to `https://brainxix-portfolio.onrender.com/admin/` → **Projects**:
- **Add project**: fill in title, description and tags (comma-separated), upload an image, tick categories, add links, then save.
- **Order**: lower numbers show first. You can edit it straight from the list.
- **Show on site**: untick to hide a project without deleting it.
- **Delete**: removes it from the site (and its image from Cloudinary).

The filter buttons (Web Apps / Django / IoT) follow the category ticks.

---

## Files changed
- `home/models.py`: new `Project` model
- `home/migrations/0001_initial.py`: creates the table
- `home/admin.py`: admin with image preview, inline order and visibility editing
- `home/views.py`: passes published projects to the page
- `home/storage.py`: sends uploads to Cloudinary
- `home/management/commands/seed_projects.py`: imports the 4 existing projects
- `home/templates/sections/projects.html`: loops over projects instead of hard-coding them
- `home/static/css/projects.css`: room for both "View Live" and "View on GitHub" on one card
- `portfolio/settings.py`: `DATABASE_URL`, Cloudinary storage, and the HTTPS/CSRF fix for the admin on Render
- `portfolio/urls.py`: serves local uploads when `DEBUG=True`
- `requirements.txt`: adds `psycopg[binary]` and `cloudinary`
