from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


engine = create_engine("sqlite:///./app.db",  connect_args={"check_same_thread": False})

session_local = sessionmaker(bind=engine, autocommit=False)

def get_db():
    db = session_local()
    try : 
        yield db 
    finally : 
        db.close() 