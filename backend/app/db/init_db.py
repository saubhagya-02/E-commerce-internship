from app.db.session import engine
from app.db.base import Base

from app.models import User


def create_tables():
    Base.metadata.create_all(bind=engine)