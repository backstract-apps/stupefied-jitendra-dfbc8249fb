

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d1ad10e7f9644d688f8a7bf205708e00-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzY0MTQyMDksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ5YTg5LThmMDEtN2EyNy04ZDdhLTJiODgwM2Q3M2VkOCJdfSwicnciOnsibnMiOlsiMDE5ZDlhODktOGYwMS03YTI3LThkN2EtMmI4ODAzZDczZWQ4Il19fSwicmlkIjoiMmI2MzRmNjctMDkwYy00MGM1LWJiMDQtMjViOTdhNzFiYTg4In0.CMGHUpZEEZGVL-q3W2HDu_cdzUAZ0e3LapETkvp_-2VxYXOJQcoj6ZjuFy-Xh80W2RMeNQb3sb5dlyLA2TZSDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

