Django Todo Task Management Application

A web-based Todo Task Management application built using Python and Django. This project demonstrates Django application structure, database integration, forms, views, URL routing, and frontend template rendering.

🚀 Technology Stack

- Backend: Python, Django
- Frontend: HTML, CSS, JavaScript
- Database: SQLite
- Version Control: Git & GitHub

✨ Project Overview

The Todo Task Management application is designed to help users organize and manage their daily tasks through a simple web interface.

📌 Key Modules

- Models: Defines the task-related database structure.
- Views: Handles application logic and user requests.
- Forms: Manages task form handling.
- Templates: Renders the user interface using HTML.
- URLs: Routes requests to the appropriate views.
- Migrations: Manages database schema changes.

📂 Project Structure

basic_todo_demo/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── todo/
│   ├── migrations/
│   ├── templates/
│   │   └── todo/
│   │       └── todo_list.html
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── tests.py
│
├── manage.py
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/kiranpampatwar/Todo-Task-project-.git

2. Navigate to the project directory

cd Todo-Task-project-

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

Windows:

venv\Scripts\activate

5. Install Django

pip install django

6. Apply database migrations

python manage.py migrate

7. Start the development server

python manage.py runserver

8. Open the application

Visit:

http://127.0.0.1:8000/

🗄️ Database

The project currently uses SQLite as its database.

Django ORM is used for database operations.

🔮 Future Enhancements

- User authentication and authorization
- Task priority management
- Task due dates and reminders
- Search and filtering
- Responsive user interface
- MySQL database integration

👩‍💻 Developer

Kiran Pampatwar

Python | Django | HTML | CSS | JavaScript

GitHub: https://github.com/kiranpampatwar

---

This project is developed as part of my Python Full Stack Development learning and portfolio.