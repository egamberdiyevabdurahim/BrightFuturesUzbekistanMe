from typing import List, Optional, TypeVar, Type
from datetime import datetime

from sqlalchemy import (
    BigInteger, String, Float, Integer, DateTime, ForeignKey, Text, Table, Column, Boolean,
    select, update, delete
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.sql import func

from database.db_setup import AsyncSessionLocal

# 1. Create a "Type Variable" that binds to our Base class
T = TypeVar('T', bound='Base')


class Base(DeclarativeBase):

    # 2. Add the type hints: cls: Type[T] and -> Optional[T]
    @classmethod
    async def get(cls: Type[T], **kwargs) -> Optional[T]:
        """Fetch a single record. IDE will now autocomplete columns!"""
        async with AsyncSessionLocal() as session:
            query = select(cls).filter_by(**kwargs)
            result = await session.execute(query)
            return result.scalars().first()

    @classmethod
    async def get_all(cls: Type[T], **kwargs) -> List[T]:
        """Fetch multiple records."""
        async with AsyncSessionLocal() as session:
            query = select(cls).filter_by(**kwargs)
            result = await session.execute(query)
            return list(result.scalars().all())

    @classmethod
    async def create(cls: Type[T], **kwargs) -> T:
        """Create a new record and return it."""
        async with AsyncSessionLocal() as session:
            new_obj = cls(**kwargs)
            session.add(new_obj)
            await session.commit()
            await session.refresh(new_obj)
            return new_obj

    @classmethod
    async def update(cls: Type[T], filters: dict, **kwargs) -> None:
        """Update a record."""
        async with AsyncSessionLocal() as session:
            stmt = update(cls).filter_by(**filters).values(**kwargs)
            await session.execute(stmt)
            await session.commit()

    @classmethod
    async def delete(cls: Type[T], **kwargs) -> None:
        """Delete a record."""
        async with AsyncSessionLocal() as session:
            stmt = delete(cls).filter_by(**kwargs)
            await session.execute(stmt)
            await session.commit()


user_lc_association = Table(
    'user_lc_association',
    Base.metadata,
    Column('user_idn', Integer, ForeignKey('users.idn', ondelete="CASCADE"), primary_key=True),
    Column('lc_idn', Integer, ForeignKey('learning_centers.idn', ondelete="CASCADE"), primary_key=True)
)


# --- 1. USERS ---
class UserModel(Base):
    __tablename__ = 'users'

    idn: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    chat_id: Mapped[int] = mapped_column(BigInteger, nullable=False)
    first_name: Mapped[str] = mapped_column(String(255))
    last_name: Mapped[str] = mapped_column(String(255))
    username: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    role: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    phone_number: Mapped[str] = mapped_column(String(20), nullable=False)

    language_code: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    about_me: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    gender: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    birth_year: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    primary_role: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    interests: Mapped[List[str]] = mapped_column(ARRAY(String), default=list)
    knowledge: Mapped[List[str]] = mapped_column(ARRAY(String), default=list)
    goals: Mapped[List[str]] = mapped_column(ARRAY(String), default=list)
    achievements: Mapped[List[str]] = mapped_column(ARRAY(String), default=list)

    latitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    longitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    region: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    projects: Mapped[List["ProjectModel"]] = relationship(back_populates="owner", cascade="all, delete-orphan")
    learning_centers: Mapped[List["LearningCenterModel"]] = relationship(
        secondary=user_lc_association, back_populates="users"
    )


# --- 2. LEARNING CENTERS ---
class LearningCenterModel(Base):
    __tablename__ = 'learning_centers'

    idn: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    institution_type: Mapped[str] = mapped_column(String(100))

    latitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    longitude: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    region: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    users: Mapped[List["UserModel"]] = relationship(secondary=user_lc_association, back_populates="learning_centers")


# --- 3. PROJECTS ---
class ProjectModel(Base):
    __tablename__ = 'projects'

    idn: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    owner_idn: Mapped[int] = mapped_column(ForeignKey("users.idn", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    looking_for_roles: Mapped[List[str]] = mapped_column(ARRAY(String), default=list)
    status: Mapped[str] = mapped_column(String(50), default='recruiting')
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    region: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    owner: Mapped["UserModel"] = relationship(back_populates="projects")


# --- 4. GROUPS (Since the bot will manage chats) ---
class TelegramGroupModel(Base):
    __tablename__ = 'telegram_groups'

    idn: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    chat_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False)
    title: Mapped[str] = mapped_column(String(255))
    added_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    region: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
