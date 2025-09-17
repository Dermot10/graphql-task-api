# Task Management GraphQL API

A simple **Task Management System** built with **FastAPI**, **Strawberry GraphQL**, and **SQLite**.  
Allows you to **add, list, toggle, and delete tasks** via GraphQL.

---

## Features

- Tasks have:
  - `id`: Unique identifier (UUID string)
  - `title`: Task description
  - `completed`: Boolean status
  - `created_at`: Timestamp of creation
  - `updated_at`: Timestamp of last update
- Optional search by title
- FastAPI dependency injection for automatic DB session handling
- Single GraphQL endpoint at `/graphql`
- Health check at `/`

---

## Setup

# Clone the repository

git clone <github.com/Dermot10>

# create virtual environment

python -m venv .venv

# Activate virtual environment

# Linux/macOS

source .venv/bin/activate

# Windows PowerShell

.\\.venv\\Scripts\\activate

# Install project requirements

pip install -r requirements.txt

# Run Web Server

uvicorn app.main:app --reload

# Open Graphql Playground in browser

Open your browser and visit: http://127.0.0.1:8000/graphql

## API Usage

### Add a task

mutation {
addTask(title: "Task Name") {
id
title
completed
createdAt
updatedAt
}
}

### List task

query {
tasks {
id
title
completed
}
}

### Get task by ID

query {
task(id: "PUT_TASK_ID_HERE") {
id
title
completed
}
}

### Toggle completion status

mutation {
toggleTask(id: "PUT_TASK_ID_HERE") {
id
title
completed
}
}

### Delete task by ID

mutation {
deleteTask(id: "PUT_TASK_ID_HERE") {
id
title
}
}

## Proposed future enhancements

pagination as tasks as complexity increases
addition of more task metadata e.g priority, due date, owner/user
delete all - mass deletion of tasks

## added enhancements

get/list endpoint by status completion
complete all tasks endpoint - mass toggling of status completion

### List tasks by completion status

query {
tasksByStatus(completed: bool) {
id
title
completed
}
}

### Toggle all task completion status' to completed

mutation {
completeAllTasks {
id
title
completed
}
}
