# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API for managing tasks with FastAPI. Practice defining routes, using HTTP methods, validating request data, and returning appropriate status codes.

## 📝 Tasks

### 🛠️ Run the FastAPI application

#### Descrição
Use the provided starter code to run a FastAPI application locally, inspect its interactive documentation, and verify its health-check route.

#### Requisitos
O programa concluído deve:

- Install FastAPI and Uvicorn using `python -m pip install "fastapi[standard]"`.
- Rename or copy `starter-code.py` to `main.py`, then start the server with `uvicorn main:app --reload`.
- Return a JSON message from `GET /` and make the interactive API documentation available at `/docs`.

### 🛠️ Create and list tasks

#### Descrição
Complete the create and list endpoints for a task API. Store tasks in memory so the API can be used without a database.

#### Requisitos
O programa concluído deve:

- Define a Pydantic model for task data with a title and a completion state.
- Create a task through `POST /tasks`, assign it a unique integer ID, and return the created task with status code `201`.
- Return all tasks through `GET /tasks`, including an empty list when no tasks have been created.
- Keep the task data available while the application process is running.

### 🛠️ Retrieve, update, and delete tasks

#### Descrição
Add endpoints that operate on one task at a time, using its ID from the URL path.

#### Requisitos
O programa concluído deve:

- Return a task through `GET /tasks/{task_id}`.
- Update a task through `PUT /tasks/{task_id}` and return the updated task.
- Delete a task through `DELETE /tasks/{task_id}` and return a successful response.
- Return status code `404` with a clear error detail when an ID does not match an existing task.