 Machine Test API

 1. How to Run Machine

- Clone the repository:
  ```bash
  git clone https://github.com/ganes500/machine-test-api.git
  cd machine-test-api
  ```

- Create and activate virtual environment:
  ```bash
  python -m venv .venv
  .venv\Scripts\activate  # For Windows
  ```

- Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

 2. How to Run DB Design

- Make sure MySQL 8+ is running (or the configured DB).
- Create the database (as per settings).
- Run migrations:
  ```bash
  python manage.py makemigrations
  python manage.py migrate
  ```

 3. How to Run the Code

- Start the server:
  ```bash
  python manage.py runserver
  ```

- Open browser and go to:
  ```
  http://127.0.0.1:8000/
  ```

- Use API tools like Postman to test endpoints.
