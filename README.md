# Cloud-Based File Storage System

A secure and user-friendly cloud storage application built with Flask and MySQL.

## Features

- User registration and authentication
- Secure file upload and storage
- File management (view, download)
- Responsive design
- Flash notifications
- Input validation

## Setup Instructions

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up MySQL database:
- Create a new database named 'file_storage'
- Update the database configuration in .env file

4. Run the application:
```bash
python app.py
```

## Environment Variables

Create a .env file with the following variables:
```
SECRET_KEY=your_secret_key
MYSQL_HOST=localhost
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DB=file_storage
```

## Project Structure

```
├── app/
│   ├── static/
│   │   ├── css/
│   │   └── uploads/
│   ├── templates/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   └── utils.py
├── .env
├── app.py
├── requirements.txt
└── README.md
``` 