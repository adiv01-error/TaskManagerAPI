# TaskManagerAPI

A simple Task Manager REST API built using Python and FastAPI.

## Features

- Create a new task
- Get all tasks
- Get a task by ID
- Update an existing task
- Delete a task

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

## Installation

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate to the project:

    cd TaskManagerAPI

Create virtual environment:

    python3 -m venv venv

Activate environment (Mac):

    source venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Run the server:

    uvicorn app.main:app --reload

## API Documentation

Open in your browser:

    http://127.0.0.1:8000/docs

## Current Status

CRUD operations completed.

SQLite database integration is planned for the next version.

