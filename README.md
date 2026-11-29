# NorBuu AI — mobile-first starter

A small Flask web app designed to work well on Android Chrome. It connects to OpenAI's Responses API from the server, not from the browser. It includes text chat, browser speech-to-text where supported, and tap-an-assistant-reply to read it aloud.

## Important
- This is a web app/PWA starter that can be added to an Android home screen. It is not yet a signed native APK.
- An OpenAI API key and internet connection are required for AI replies. API usage may cost money; set a budget/usage limit with the API provider and ask a parent/guardian to help manage billing if needed.
- Never put your API key in `static/app.js`, HTML, screenshots, or a public repository.
- Speech recognition support depends on browser/device and usually requires HTTPS. The microphone permission is requested by the browser.
- The app does not save chats to a database; the current conversation stays in page memory and is lost on refresh.

## Run locally
1. Install Python 3.10+ and create a virtual environment.
2. `pip install -r requirements.txt`
3. Set `OPENAI_API_KEY` as an environment variable (do not commit it).
4. `python app.py`
5. Open `http://127.0.0.1:5000`.

## Deploy
Deploy this Flask project to a trusted Python host that supports environment secrets and HTTPS.
Set server-side secrets:
- `OPENAI_API_KEY` = your API key
- `OPENAI_MODEL` = `gpt-4.1-mini` (or a model available to your API project)

Start command: `gunicorn app:app`

## Android install
1. Open your deployed HTTPS website in Chrome on Android.
2. Open Chrome menu (⋮).
3. Choose **Install app** or **Add to Home screen**.
4. Allow microphone permission when you use voice input.
5. To speak a reply, tap the assistant's reply bubble.

## Production improvements before public launch
Add user authentication, rate limiting, request quotas, abuse protection, privacy notice, data deletion controls, and monitoring. Do not expose the endpoint as an unlimited public proxy. Add database-backed encrypted chat storage only if you really need persistent history.
