# Backend Challenge Project
This project provides an endpoint, `POST /api/v1/organization/<id:int>/variables/`, that allows a user to create variables for their organization. Variables are used to calculate metrics from user data. Each variable belongs to a `VariableGroup`, which is a set of variables. Note: in this endpoint, users can only create variables, not variable groups.

## Project Structure

- `backend_challenge/` - Main Django backend project.
    - `core/` - Core Django settings and configuration.
    - `users/` - User management app (models, views, etc.).
    - `variables/` - Variables management app, including API endpoints and tests.
        - `tests/` - Contains test files for the variables app.
    - `Dockerfile`, `docker-compose.yml` - Docker configuration files.
    - `requirements.txt` - Python dependencies.

## Setup with Docker

1. **Build and start the containers:**
   ```sh
   make up
   ```
   This will build the Docker image and start the Django backend service.

2. **Run tests:**
   ```sh
   make test
   ```

## Virtual Environment Setup
- For local development without Docker, you can use a Python virtual environment:

1. Create a virtual environment using the `venv` module:
   ```sh
   python3 -m venv venv
   ```
2. Activate the virtual environment:
    - On macOS/Linux:
      ```sh
      source venv/bin/activate
      ```
    - On Windows:
      ```sh
      venv\Scripts\activate
      ```
3. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
4. Run the development server or tests as needed.


## Challenge Requirements

- The test suite is located in `variables/tests/test_api.py`.
- Fix the test `test_create_variables_returns_success` to return a 200 instead of a 500.
- Pay attention to the `variables/views.py` file, which contains the logic for the API endpoint, would you make any other change?.
