from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    location_latitude = Column(Float, primary_key=False )
    location_longitude = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Swipes(Base):
    __tablename__ = 'swipes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    swiper_user_id = Column(Integer, primary_key=False )
    swiped_user_id = Column(Integer, primary_key=False )
    action_type = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Matches(Base):
    __tablename__ = 'matches'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user1_id = Column(Integer, primary_key=False )
    user2_id = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Messages(Base):
    __tablename__ = 'messages'
    id = Column(Integer, primary_key=True, autoincrement=True )
    match_id = Column(Integer, primary_key=False )
    sender_user_id = Column(Integer, primary_key=False )
    content = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Reports(Base):
    __tablename__ = 'reports'
    id = Column(Integer, primary_key=True, autoincrement=True )
    reporter_user_id = Column(Integer, primary_key=False )
    reported_user_id = Column(Integer, primary_key=False )
    reason = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


