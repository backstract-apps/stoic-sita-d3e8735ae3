

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-41145ad64dd14be4b13b26c891403a0d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMxNTEyODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkODBkLTU0MDEtNzQ3Mi1iMTNkLTc4ZDRlZDVmOGY1ZSJdfSwicnciOnsibnMiOlsiMDE5Y2Q4MGQtNTQwMS03NDcyLWIxM2QtNzhkNGVkNWY4ZjVlIl19fSwicmlkIjoiOTJlYTRjZDgtNGNiNi00ZGUzLTg5NmItZmFlYmE2MzM0MGFjIn0.iiW55kLBGOrD5M3WqpS93NMdu92xL9DFe54Y9xV4te0ML9bft3i_nFwnbPn_oSBP_ITwdc2Qc6mAzWwOOu08CQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

