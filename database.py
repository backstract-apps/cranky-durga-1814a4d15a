

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a9ca9533c8a6432e91c62d291f154116-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg0NTk4MDksInAiOnsicm9hIjp7Im5zIjpbIjgxYTAyYjZhLWI4YjktNDc4Mi04YzJjLTBlOTA2YzI0NjUxMiJdfSwicnciOnsibnMiOlsiODFhMDJiNmEtYjhiOS00NzgyLThjMmMtMGU5MDZjMjQ2NTEyIl19fSwicmlkIjoiYWZhNDA3NjYtNmQwNi00Njc3LWI1MmItZjM4NWFlZjQ5YjhmIn0.Eay5Mb_RmaU3FBms3MWHLJufa2Y7mAkSw8Hf_Tr0OdTfNjucVhpvZvNemB0xoA1ALNwcCpTUIk_q22cmwY_fBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

