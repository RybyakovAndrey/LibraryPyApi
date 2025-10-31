from typing import List

from sqlalchemy import func
from sqlmodel import select
from app.books.models.author import Author
from app.books.models.book import Book
from app.books.models.book_author import BookAuthor
from app.database.db import AsyncSession

class AuthorRepository:

    @staticmethod
    async def get_or_create(session: AsyncSession, key: str, name: str = "Unknown") -> Author:
        result = await session.execute(select(Author).where(Author.key == key))
        author = result.scalar_one_or_none()
        if not author:
            author = Author(key=key, name=name)
            session.add(author)
            await session.commit()
            await session.refresh(author)
        return author

    @staticmethod
    async def get_author_by_key(session: AsyncSession, key: str) -> Author:
        result = await session.execute(select(Author).where(Author.key == key))
        return result.scalars().first()

    @staticmethod
    async def get_authors_by_book_key(session: AsyncSession, key: str) -> List[Author]:
        statement = (
            select(Author)
            .join(BookAuthor, Author.key == BookAuthor.author_key)
            .where(BookAuthor.book_key == key)
        )

        result = await session.execute(statement)
        authors = result.scalars().all()

        return list(authors)

    @staticmethod
    async def get_authors_by_name(session: AsyncSession, name: str):
        statement = (
            select(Author)
            .where(func.lower(Author.name).like(f"%{name.lower()}%"))
        )

        result = await session.execute(statement)
        return result.scalars().all()