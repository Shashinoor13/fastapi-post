
# FastAPI Assessment

This is a FastAPI application that provides a set of public and admin endpoints for managing users and posts.

## Architecture

The application is divided into the following modules:

- **app**: The main application module.
    - **routers**: Contains the FastAPI routers for the different endpoints.
    - **models**: Contains the SQLAlchemy models for the database tables.
    - **schemas**: Contains the Pydantic schemas for data validation.
    - **services**: Contains the business logic for the application.
    - **tasks**: Contains the Celery tasks.
    - **grpc**: Contains the gRPC service for token validation.
- **alembic**: Contains the Alembic migrations for the database.

## Setup

1. **Clone the repository**

2. **Create a `.env` file**

   Create a `.env` file in the root of the project and add the following environment variables:

   ```
   DATABASE_URL=postgresql://user:password@localhost:5432/mydatabase
   SECRET_KEY=your_secret_key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   REFRESH_TOKEN_EXPIRE_MINUTES=10080
   ```

3. **Run the application**

   To run the application, you will need to have Docker and Docker Compose installed. Once you have them installed, you can run the following command to start the application:

   ```
   docker-compose up -d --build
   ```

   This will start the following services:

   - **app**: The FastAPI application.
   - **postgres**: The PostgreSQL database.
   - **redis**: The Redis server.
   - **celery**: The Celery worker.
   - **celery-beat**: The Celery beat scheduler.
   - **grpc**: The gRPC server.

4. **Apply database migrations**

   To apply the database migrations, run the following command:

   ```
   docker-compose exec app alembic upgrade head
   ```

## Usage

The API documentation is available at `http://localhost:8000/docs`.

Please use **email** and **password** used during registering to login and to Authenticate leave the clientId and ClientSecret empty and leave the scopes empty.

use admin@admin.com and admin as admin credentials
```
docker-compose exec postgres psql -U user -d mydatabase -c "INSERT INTO users (email, hashed_password, is_admin, is_active) VALUES ('admin@admin.com', '\$2a\$12\$lt2Mqg79JqrQbO6VhnzAyOSRrz61p7jkLhDzGx/IeS7r9zyx2WiSe', TRUE, TRUE);"
```
