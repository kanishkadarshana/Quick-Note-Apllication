# Smart Revision Diary

A simple and user-friendly note-taking application built using Python Flask, SQLite, HTML, CSS and JavaScript. It helps students save, organize and revise their study notes.

## Features

- Create and save revision notes
- Edit and delete notes
- Organize notes by subject
- Search and filter notes
- Mark favourite notes
- Pin important notes
- Set revision reminders with browser notifications
- Live word counter
- Download all notes as a TXT file
- Track note creation and last-updated dates
- Mark notes as completed
- View subject-wise study progress
- Dashboard with note statistics
- SQLite database for persistent storage

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure

```text
Quick-Note-Application/
│
├── app.py
├── notes.db
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Quick-Note-Application
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## Database

The application uses SQLite to store notes.

The notes table contains:
- id
- text
- subject
- created_at
- updated_at
- is_favorite
- is_pinned
- reminder_at
- is_completed

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /notes | Retrieve notes |
| POST | /notes | Save a new note |
| PUT | /notes/id | Update a note |
| DELETE | /notes/id | Delete a note |
| PATCH | /notes/id/favorite | Update favourite status |
| PATCH | /notes/id/pin | Pin or unpin a note |
| PATCH | /notes/id/complete | Update completion status |

## Future Enhancements

- User login and authentication
- Cloud database integration
- Email and mobile reminders
- Export notes as PDF

## Author

Developed as a student project using Python Flask and SQLite.
## Project Screenshots

### Dashboard
![Dashboard](dashboard.png)

### Subject-wise Progress
![Progress](progress.png)

### Notes
![Notes](notes.png)