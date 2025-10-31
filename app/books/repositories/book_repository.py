from typing import List, Optional
from sqlmodel import select

from app.books.models.book import Book
from app.books.models.book_author import BookAuthor
from app.books.models.book_subject import BookSubject
from app.database.db import AsyncSession

class BookRepository:

    @staticmethod
    async def add_book(session: AsyncSession, book: Book) -> Book:
        session.add(book)
        await session.commit()
        await session.refresh(book)
        return book

    @staticmethod
    async def get_all_books(session: AsyncSession) -> List[Book]:
        result = await session.execute(select(Book))
        return result.scalars().all()

    @staticmethod
    async def get_books_by_title(session: AsyncSession, title: str):
        from sqlalchemy import func
        statement = select(Book).where(func.lower(Book.title).like(f"%{title.lower()}%"))
        result = await session.execute(statement)
        return result.scalars().all()

    @staticmethod
    async def get_books_keys_by_author_keys(session: AsyncSession, authors: List[str]):
        pass # Реализовать

    @staticmethod
    async def get_books_by_subject(session: AsyncSession, subject: str):
        from sqlalchemy import func

        statement = (
            select(Book)
            .join(BookSubject, Book.key == BookSubject.book_key)
            .where(func.lower(BookSubject.subject).like(f"%{subject.lower()}%"))
        )

        result = await session.execute(statement)
        return result.scalars().all()

    @staticmethod
    async def get_subject_by_book(session: AsyncSession, key: str):
        statement = (
            select(BookSubject.subject)
            .where(BookSubject.book_key == key)
        )

        result = await session.execute(statement)
        return result.scalars().all()


    @staticmethod
    async def get_book_by_key(session: AsyncSession, key: str):
        statement = select(Book).where(Book.key == key)
        result = await session.execute(statement)
        return result.scalar_one_or_none()

    @staticmethod
    async def get_books_by_author_key(session: AsyncSession, key: str):
        statement = (
            select(BookAuthor.book_key)
            .where(BookAuthor.author_key == key)
        )
        result = await session.execute(statement)
        return result.scalars().all()