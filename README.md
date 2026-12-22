# My Little Notes ♡

**Quick Note Application**

My Little Notes is a simple note-taking website. You can write notes, save them, view them, and delete them whenever you want.

It has two cute designs: Girl Theme 🎀 and Boy Theme 🏎️.

## Features

- Write and save notes easily.
- View all your saved notes.
- Show the newest notes first.
- Display the date and time of each note.
- Prevent users from saving empty notes.
- Keep notes saved even after restarting the server.
- Delete notes with a confirmation message.
- Switch between Girl Theme and Boy Theme.
- Remember your selected theme even after refreshing the page.
- Show success and error messages.
- Works on both laptops and mobile phones.

## Technologies Used

- **Python** – Backend programming
- **Flask** – Web application framework
- **SQLite** – Stores saved notes
- **HTML** – Creates the webpage
- **CSS** – Designs the webpage
- **JavaScript** – Makes the application interactive
- **Fetch API** – Sends and receives data without refreshing the page

## Project Folder Structure

```text
quick-note-app/
│
├── app.py
├── test_app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── girl.png
│   └── boy.png
│
└── static/
    ├── index.html
    ├── style.css
    ├── app.js
    │
    ├── assets/
    │   ├── girl/
    │   └── boy/
    │
    └── fonts/
```

## How to Install and Run

Follow these simple steps to run the project on your computer.

**Step 1: Create a virtual environment**

```bash
python -m venv venv
```

**Step 2: Activate the virtual environment**

For Windows (Git Bash):

```bash
source venv/Scripts/activate
```

For Windows (PowerShell):

```powershell
venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source venv/bin/activate
```

**Step 3: Install the required packages**

```bash
pip install -r requirements.txt
```

**Step 4: Start the application**

```bash
python app.py
```

**Step 5: Open the application**

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Your Quick Note application is now ready to use!

To stop the application, press `Ctrl + C` in the terminal.

## API Routes

The application uses these three API routes:

| Method | Route | Purpose |
|---|---|---|
| GET | `/notes` | View all saved notes |
| POST | `/notes` | Save a new note |
| DELETE | `/notes/<id>` | Delete a selected note |

## Database

The application uses SQLite to store notes.

Each note contains:
- ID – Unique number for each note.
- Text – The content of the note.
- Created At – The date and time when the note was saved.

The database file `notes.db` is created automatically when the application runs. It is not uploaded to GitHub.

## Testing

The project includes automated tests to check whether the application works correctly.

Run the tests using:

```bash
python -m pytest -v
```

The tests check:
- Whether notes can be saved.
- Whether the newest notes appear first.
- Whether empty notes are rejected.
- Whether delete functionality works.
- Whether database errors are handled correctly.

## Screenshots

### Girl Theme 🎀

![Girl Theme](screenshots/girl.png)

### Boy Theme 🏎️

![Boy Theme](screenshots/boy.png)

---

**Thank you for visiting My Little Notes! ♡**
