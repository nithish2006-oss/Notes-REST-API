# 📝 Notes REST API

A RESTful Notes Management API built using **Python, Flask, and MongoDB**. This project allows users to create, retrieve, update, delete, search, and filter notes through REST API endpoints.

## 🚀 Features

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
- JSON-based API responses

## 🛠️ Tech Stack

- **Language:** Python 3
- **Framework:** Flask
- **Database:** MongoDB
- **Database Driver:** PyMongo
- **Cross-Origin Support:** Flask-CORS
- **Environment Configuration:** Python-dotenv

## 📁 Project Structure

```text
Notes-REST-API/
│
├── app/
│   ├── models/
│   ├── routes/
│   │   └── notes.py
│   └── __init__.py
│
├── .env
├── .gitignore
├── requirements.txt
└── run.py
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/nithish2006-oss/Notes-REST-API.git
cd Notes-REST-API
```

### 2. Create a Virtual Environment

```bash
py -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
MONGO_URI=mongodb://localhost:27017/
DB_NAME=notes_db
```

Make sure MongoDB is installed and running before starting the application.

### 6. Run the Application

```bash
python run.py
```

The API server will be available at:

```text
http://127.0.0.1:5000
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/notes/` | Create a new note |
| GET | `/api/notes/` | Retrieve all notes |
| GET | `/api/notes/<id>` | Retrieve a note by ID |
| PUT | `/api/notes/<id>` | Update an existing note |
| DELETE | `/api/notes/<id>` | Delete a note |

## 🔍 Search Notes

Search notes using a keyword:

```http
GET /api/notes/?search=Python
```

## 🗂️ Category Filtering

Retrieve notes belonging to a specific category:

```http
GET /api/notes/?category=Projects
```

## 📄 Pagination

Retrieve notes page by page:

```http
GET /api/notes/?page=1&limit=5
```

## 🔗 Combined Filtering

Search and filter notes together with pagination:

```http
GET /api/notes/?search=Flask&category=Projects&page=1&limit=5
```

## 👨‍💻 Author

**Nithish K.S**  
Java Full Stack Developer | Python Developer | Data Analyst

🌐 **Portfolio:** https://nithish2006-oss.github.io/Nithish-Portfolio-/

💻 **GitHub:** https://github.com/nithish2006-oss

---

⭐ If you find this project useful, consider giving it a star!
