from fastapi import FastAPI
from . models import db_models

from .database.db_connection import engine

from .routers import User_routes, auth
# Create all tables
db_models.Base.metadata.create_all(bind=engine)

app = FastAPI(title ='User Authentication API',description="""
            This API provides user authentication functionality including user registration, login, and token-based access control.

            ### Features:
            - **User Registration**: Create a new user account with email/username and password.
            - **User Login**: Authenticate existing users and return a secure access token.
            - **JWT Authentication**: Secure API access using JSON Web Tokens (JWT).
            - **Password Hashing**: Passwords are stored securely using hashing (e.g., bcrypt).
            - **Token Validation**: Protected endpoints require a valid token for access.

            This API is designed to be easily integrated with frontend apps or other services requiring authentication.
                """,
    version="1.0.0")


app.include_router(User_routes.router)
app.include_router(auth.router)
@app.get('/')
def root():
    return {'Welcome': 'To User Authentication API'}
