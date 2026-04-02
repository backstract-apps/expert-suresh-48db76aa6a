

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-09e9cd10167b48588f4208e5d2c28f94-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzUxMTMzNzUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ0ZDAwLTZkMDEtNzBkYy04Mjc0LWIyNjU2ZDA1Y2I5MSJdfSwicnciOnsibnMiOlsiMDE5ZDRkMDAtNmQwMS03MGRjLTgyNzQtYjI2NTZkMDVjYjkxIl19fSwicmlkIjoiMWVkNzA2NzUtODI1Ni00M2JiLWEzNzYtNjgwM2EyYWI0ZDYyIn0.cU13TV7bksd1KiGSXBxe38qbueg0jKQ4sFOU3K2La4H0y8WTV7ACUIUfBq8f5f0bc9-wKH7pZM5iiwFA4rVMAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

