# Innovartus Demo App

A minimal Flask app built for Case Study 3 (Innovartus — SaaS & DevOps),
demonstrating a PaaS deployment pipeline with CI/CD and monitoring.

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000` and `http://localhost:5000/api/status`.

## Deploy to Render (recommended — fastest for this case study)

1. Push this folder to a new GitHub repository.
2. Go to https://render.com and sign in with GitHub.
3. Click **New +** → **Web Service** → select your repo.
4. Render will auto-detect the `render.yaml` config, or set manually:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Click **Create Web Service** — Render builds and deploys automatically.
6. Every future `git push` to your main branch triggers an automatic redeploy.

## Deploy to Vercel (alternative)

Vercel favors Node/static/serverless apps more than Flask; if you go this
route, consider using Vercel's Python runtime support or converting the
app to a serverless function per Vercel's Python quickstart.

## Endpoints

- `GET /` — simple HTML landing page
- `GET /api/status` — JSON health check with a timestamp, useful for
  confirming the deploy is live and for basic uptime monitoring
