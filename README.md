# My Little Notes ♡ (Quick Note Application)

A pastel diary-style note-taking web app: write a note, save it, and see all your notes, newest first.

## Features
- Save notes without reloading the page
- Newest notes first, with date and time
- Empty and space-only notes are rejected (browser and server)
- Notes stay saved after a server restart
- Success, error and "no notes yet" messages
- Two themes (Girl: pastel diary, Boy: racing game), remembered with localStorage
- Delete a note, with a confirmation step
- Works on laptop and mobile screens

## Technologies
Python, Flask, SQLite, HTML, CSS, JavaScript (`fetch()`)

## Folder structure
```
quick-note-app/
├── app.py             Flask backend and database
├── test_app.py        Automated API tests
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots/       girl.png and boy.png
└── static/
    ├── index.html
    ├── style.css
    ├── app.js
    ├── assets/        cropped stickers (girl/ and boy/)
    └── fonts/         Caveat and Nunito (license included)
```
`notes.db` is created automatically and is not committed.

## Installation
Needs Python 3.9 or newer. Run these inside the project folder.

```bash
python -m venv venv
```
Activate it:
- Windows (PowerShell): `venv\Scripts\Activate.ps1`
- Windows (Command Prompt): `venv\Scripts\activate.bat`
- macOS / Linux: `source venv/bin/activate` (use `python3` above if `python` is not found)

```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser. Press `Ctrl+C` to stop.

## API routes
| Method | Route | Description | Success | Errors |
|---|---|---|---|---|
| GET | `/notes` | All notes, newest first | 200, list of notes | 500 |
| DELETE | `/notes/<id>` | Delete one note | 200 | 404, 500 |
| POST | `/notes` | Save `{"text": "Buy milk"}` | 201, saved note | 400, 500 |

A note looks like `{"id": 1, "text": "Buy milk", "created_at": "2026-01-01T10:00:00+00:00"}` (time in UTC). Errors look like `{"error": "message"}`.

## Testing
Automated:
```bash
python -m unittest -v
```
Manual:
1. Save one note, then several. The newest should be on top.
2. Try an empty note and a spaces-only note. Both should show an error.
3. Switch themes: the same notes stay, and the choice survives a refresh.
4. Restart the server and reload the page. Notes should still be there.
5. In browser developer tools, turn on device view and check a phone size.

## Screenshot
![Girl Theme](screenshots/girl.png)
![Boy Theme](screenshots/boy.png)
