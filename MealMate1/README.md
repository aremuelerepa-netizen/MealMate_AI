# MealMate

A small Flask app that provides an AI assistant for food vendors.

## Environment

Set the required environment variables before running or deploying the app:

- `GROQ_API_KEY` (preferred) or `OPENAI_API_KEY` — API key for the Groq/OpenAI-compatible API.
- `PORT` (optional) — port the app should listen on (default 5000).

**Note:** For clarity, open `.env.example` and look at line 5 — it contains the placeholder:
```
GROQ_API_KEY=Ahmad
```
Replace `Ahmad` with your real API key, or set the environment variable `GROQ_API_KEY` on your host. Do NOT commit real keys.

Do NOT commit your real keys. Use `.env` locally and add `.env` to `.gitignore`.

## Local development

1. Create a `.env` file (or set env vars directly):

   ```powershell
   $env:GROQ_API_KEY = "your_key_here"
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run locally (development server):

   ```bash
   python app.py
   ```

4. Or run via `gunicorn` for a production-like server:

   ```bash
   gunicorn app:app
   ```

## Sanity check helper

Run the sanity script to verify that the `GROQ_API_KEY` is set:

```bash
python scripts/sanity_check.py
```

This script exits with non-zero if the key is missing.

## Deployment notes

- Make sure you **rotate** any compromised key and set the new key in your hosting provider's environment/secrets interface.
- Use the created `Procfile` (not `Procfile.txt`): `web: gunicorn app:app`
- Check logs on deploy to ensure the app started properly (look for gunicorn worker start and no missing-key runtime error).

### Deploying to Render

1. Push your repository and branch to GitHub.
2. On Render, create a new **Web Service** and connect it to the repo.
3. In the service **Environment** → **Environment Variables**, add:
   - `GROQ_API_KEY` = **(your real key)**
4. Deploy (or trigger a redeploy). Check Render's service logs for successful startup.

> Security: Do **not** commit real keys to the repo. If a key was exposed, rotate it immediately and consider purging it from git history.
