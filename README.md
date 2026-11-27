# Chibuoke Hanson Ezegbu — Portfolio

A responsive Django portfolio website that showcases my work as a backend developer and Electronic Engineering graduate. It highlights my Python, Django, PostgreSQL, web-development, and IoT experience.

## Features

- Responsive single-page portfolio
- About, skills, projects, experience, and contact sections
- Downloadable CV
- Project-category filters
- Light and dark theme toggle
- Accessible navigation, skip link, and reduced-motion-friendly interactions

## Tech stack

- Python and Django
- HTML, CSS, and JavaScript
- SQLite for local development
- PostgreSQL for production

## Run locally

1. Create and activate a virtual environment.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Apply migrations:

   ```bash
   python manage.py migrate
   ```

4. Start the server:

   ```bash
   python manage.py runserver
   ```

5. Visit `http://127.0.0.1:8000/`.

## Managing content from the admin

Your projects, skills, experience, hero/about text, contact details and social
links live in the database and are edited at `/admin`, with no code changes.

### First-time setup

```bash
python manage.py makemigrations home   # creates the migration files - commit them
python manage.py migrate
python manage.py seed_portfolio        # loads the existing content once (safe to re-run)
python manage.py createsuperuser
python manage.py runserver
```

Then open `http://127.0.0.1:8000/admin/` and log in.

### What you can edit

| Admin section | What it controls |
| --- | --- |
| Site profile | Hero text, about text, stats, email, location, CV link |
| Projects | Cards in the projects grid (title, description, tags, links, image, order, show/hide) |
| Project categories | The filter buttons above the projects grid |
| Skill categories | Skill cards, with the skills inside each one |
| Experience | Timeline entries |
| Social links / Phone numbers | Contact section and hero icons |

Project images: paste an image link into **Image link**. Images already in
`home/static/images` keep working through the **Advanced > Static image** field.

### Deploying

- Set `DATABASE_URL` to a hosted PostgreSQL database and install `psycopg[binary]`
  (add it to `requirements.txt`). Without this, hosts that wipe local files on
  redeploy (Render's free tier does) will also wipe your admin edits.
- Add `python manage.py migrate && python manage.py seed_portfolio` to your build
  or start command. `seed_portfolio` does nothing once content exists.
- If you use a custom domain, add it to `CSRF_TRUSTED_ORIGINS` so admin login works.

## Contact

- Email: [ezegbuhanson@gmail.com](mailto:ezegbuhanson@gmail.com)
- GitHub: [Brainxix](https://github.com/Brainxix)
- LinkedIn: [Chibuoke Ezegbu](https://www.linkedin.com/in/chibuoke-ezegbu-a5b259237)
