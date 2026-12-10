# ?? Notes REST API

A RESTful Notes Management API built using **Python, Flask, and MongoDB**. This project allows users to create, manage, search, update, and delete notes through REST API endpoints.

## ?? Features

- Create new notes
- Retrieve all notes
- Retrieve individual notes by ID
- Update existing notes
- Delete notes
- Search notes by title and content
- Filter notes by category
- Pagination support
- Input validation
- MongoDB database integration
- JSON responses

## ??? Tech Stack

- Python 3
- Flask
- MongoDB
- PyMongo
- Flask-CORS
- Python-dotenv

## ?? Project Structure

```text
Notes-REST-API/
¦
+-- app/
¦   +-- models/
¦   +-- routes/
¦   ¦   +-- notes.py
¦   +-- __init__.py
¦
+-- .env
+-- .gitignore
+-- requirements.txt
+-- run.py
```

## ?? Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/nithish2006-oss/Notes-REST-API.git
cd Notes-REST-API
```

### 2. Create Virtual Environment

```bash
py -m venv venv
```

### 3. Activate Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file:

```env
MONGO_URI=mongodb://localhost:27017/
DB_NAME=notes_db
```

### 6. Run Application

```bash
python run.py
```

Server:

`http://127.0.0.1:5000`

## ?? API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/notes/` | Create a note |
| GET | `/api/notes/` | Get all notes |
| GET | `/api/notes/<id>` | Get note by ID |
| PUT | `/api/notes/<id>` | Update a note |
| DELETE | `/api/notes/<id>` | Delete a note |

## ?? Search Notes

`GET /api/notes/?search=Python`

## ?? Category Filtering

`GET /api/notes/?category=Projects`

## ?? Pagination

`GET /api/notes/?page=1&limit=5`

## ?? Combined Filtering

`GET /api/notes/?search=Flask&category=Projects&page=1&limit=5`

## ????? Author

**Nithish K.S**

GitHub: https://github.com/nithish2006-oss