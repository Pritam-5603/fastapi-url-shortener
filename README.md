# URL Shortener API

A simple URL Shortener API built with **FastAPI**, **SQLAlchemy**, and **MySQL**. It converts long URLs into shorter links and redirects users to their original destinations.

## Features

- Create shortened URLs using random 6-character codes.
- Check for existing short codes before saving.
- Store URL mappings in a MySQL database.
- Redirect users to the original URL using the short code.
- Return a 404 error for invalid short codes.
- Track the number of clicks on each shortened URL.
- Manage database schema changes using Alembic.

## Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Database:** MySQL
- **ORM:** SQLAlchemy
- **Database Migrations:** Alembic
- **Validation:** Pydantic
- **Code Generation:** Python `secrets` and `string` modules

## Project Structure

```text
URL-Shortener/
│
├── main.py
├── models.py
├── database.py
├── migrations/
│   ├── versions/
│   └── env.py
├── alembic.ini
├── .env
├── .gitignore
└── requirements.txt
```

*Your actual project structure may differ.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd URL-Shortener
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=mysql+pymysql://USERNAME:PASSWORD@localhost:3306/url_shortener_db
```

Replace the placeholders with your MySQL credentials.

### 5. Run database migrations

```bash
alembic upgrade head
```

### 6. Start the FastAPI server

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API status |
| POST | `/urls` | Create a shortened URL |
| GET | `/{short_code}` | Redirect to the original URL |

## API Usage

### Create a shortened URL

**POST** `/urls`

Request body:

```json
{
    "original_url": "https://www.wikipedia.org/"
}
```

Example response:

```json
{
    "original_url": "https://www.wikipedia.org/",
    "short_code": "XfOBfF",
    "short_url": "http://localhost:8000/XfOBfF"
}
```

### Redirect to the original URL

Open the generated short URL in your browser:

```text
http://localhost:8000/XfOBfF
```

The API looks up the short code in the database, increments its click count, and redirects the browser to the original URL.

### Invalid short code

If a short code doesn't exist, the API returns:

```json
{
    "detail": "No URL Founded"
}
```

With HTTP status code `404`.

## API Documentation

FastAPI automatically generates interactive API documentation.

After starting the server, visit:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Future Improvements

- Deploy the API to a public hosting service.
- Add URL analytics and statistics.
- Improve handling of simultaneous code-generation requests.
- Add automated testing.
- Support custom short codes.

## Author

Developed as a personal backend development project to practise REST APIs, database integration, and URL redirection using FastAPI.