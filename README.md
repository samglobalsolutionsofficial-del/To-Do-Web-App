# Todo App

A simple Flask-based todo application with user authentication.

## Features

- User authentication (login/logout)
- Create, view, and manage tasks
- Toggle task status (Pending → Working → Done)
- Clear all tasks
- Responsive Bootstrap 5 UI
- Flash notifications

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:
```bash
cp .env.example .env
```

5. Edit `.env` and set your SECRET_KEY:
```
SECRET_KEY=your-random-secret-key-here
DATABASE_URL=sqlite:///todo.db
```

## Running the Application

```bash
python run.py
```

The app will be available at `http://127.0.0.1:5000`

## Default Credentials

- Username: `Admin`
- Password: `1234`

## Deployment

For production deployment:

1. Use a production WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

2. Set environment variables for production:
- Use a strong random SECRET_KEY
- Consider using PostgreSQL instead of SQLite for production
- Set up proper logging and error handling

3. Use a production web server (Nginx, Apache) as a reverse proxy

## Project Structure

```
todo_app/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes/
│   │   ├── auth.py
│   │   └── tasks.py
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   └── templates/
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       └── tasks.html
├── run.py
├── requirements.txt
├── .env.example
└── README.md
```
