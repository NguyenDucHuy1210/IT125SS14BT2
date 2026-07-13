from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


DATABASE_URL = "mysql+pymysql://root:huydaobang098@localhost:3306/test_mysql"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False,bind=engine,autocommit=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Base = declarative_base()