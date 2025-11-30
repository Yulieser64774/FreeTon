from sqlalchemy import create_engine, Column, Integer, BigInteger, String, DateTime, Boolean, Numeric, ForeignKey, JSON, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.pool import NullPool
from bot.config import DATABASE_URL

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    tg_id = Column(BigInteger, unique=True, nullable=False)
    username = Column(String)
    first_name = Column(String)
    last_name = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    referrer_id = Column(BigInteger, nullable=True)
    balance = Column(Numeric, default=0)
    is_admin = Column(Boolean, default=False)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String)
    reward = Column(Numeric, default=0)
    required_action = Column(String)
    payload = Column(JSON)
    active = Column(Boolean, default=True)

class TaskCompletion(Base):
    __tablename__ = "task_completions"
    id = Column(Integer, primary_key=True)
    task_id = Column(Integer, ForeignKey("tasks.id"))
    tg_id = Column(BigInteger)
    completed_at = Column(DateTime(timezone=True), server_default=func.now())
    rewarded = Column(Boolean, default=False)
    task = relationship("Task")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}, poolclass=NullPool)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)
