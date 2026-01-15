# API Documentation

## Endpoints

### Health Check

- **GET /health**
  - Returns server health status.

  ```bash
  curl -X GET http://localhost:8000/health
  ```

### Tasks

#### Create Task

- **POST /api/v1/{user_id}/tasks**
  - Creates a new task for the user.
  - Body: `{"title": "Task Title", "description": "Optional description"}`

  ```bash
  curl -X POST http://localhost:8000/api/v1/user123/tasks \
       -H "Content-Type: application/json" \
       -d '{"title": "Buy groceries", "description": "Milk, eggs, bread"}'
  ```

#### List Tasks

- **GET /api/v1/{user_id}/tasks**
  - Retrieves all tasks for the user, sorted by newest first.

  ```bash
  curl -X GET http://localhost:8000/api/v1/user123/tasks
  ```

#### Get Task

- **GET /api/v1/{user_id}/tasks/{task_id}**
  - Retrieves a specific task by ID.

  ```bash
  curl -X GET http://localhost:8000/api/v1/user123/tasks/123e4567-e89b-12d3-a456-426614174000
  ```

#### Update Task

- **PUT /api/v1/{user_id}/tasks/{task_id}**
  - Updates task properties.
  - Body: `{"title": "New Title", "completed": true}`

  ```bash
  curl -X PUT http://localhost:8000/api/v1/user123/tasks/123e4567-e89b-12d3-a456-426614174000 \
       -H "Content-Type: application/json" \
       -d '{"completed": true}'
  ```

#### Delete Task

- **DELETE /api/v1/{user_id}/tasks/{task_id}**
  - Deletes a task.

  ```bash
  curl -X DELETE http://localhost:8000/api/v1/user123/tasks/123e4567-e89b-12d3-a456-426614174000
  ```
