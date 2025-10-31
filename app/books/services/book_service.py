from typing import List, Optional

from app.books.Mapper.book_mapper import BookMapper
from app.books.models.DTO.book_short import BookShortDTO
from app.books.models.author import Author
from app.books.models.book import Book
from app.books.repositories.book_repository import BookRepository
from app.books.repositories.author_repository import AuthorRepository
from app.database.db import AsyncSession


class BookService:

    @staticmethod
    async def add_book(session: AsyncSession, key: str, title: str, author_key: str) -> Book:
        await AuthorRepository.get_or_create(session, author_key)
        book = Book(key=key, title=title)
        return await BookRepository.add_book(session, book)

    @staticmethod
    async def get_books(session: AsyncSession) -> List[Book]:
        return await BookRepository.get_all_books(session)

    @staticmethod
    async def get_short_books(session: AsyncSession,
                              title: Optional[str] = None,
                              author: Optional[str] = None,
                              subject: Optional[str] = None) -> List[BookShortDTO]:

        result_books = set()

        if any([title, author, subject]):
            if title is not None:
                books_with_title = await BookRepository.get_books_by_title(session, title)
                result_books.update(book.key for book in books_with_title)

            if subject is not None:
                books_with_subject = await BookRepository.get_books_by_subject(session, subject)
                if result_books:
                    result_books.intersection_update(book.key for book in books_with_subject)

            if author is not None:
                authors = await AuthorRepository.get_authors_by_name(session, author)
                books_with_author = await BookService.get_books_by_authors(session, authors)

                if result_books:
                    result_books.intersection_update(book.key for book in books_with_author)
        else:
            all_books = await BookRepository.get_all_books(session)
            result_books = {book.key for book in all_books}

        short_books = []

        for book_key in result_books:
            short_books.append(await BookMapper.to_short_dto(session, book_key))

        return short_books

    @staticmethod
    async def get_books_by_authors(session: AsyncSession, authors: List[Author]):
        books = []
        for author in authors:
            book_keys = await BookRepository.get_books_by_author_key(session, author.key)
            for b_key in book_keys:
                books.append(await BookRepository.get_book_by_key(session, b_key))
        return books

    @staticmethod
    async def get_book_details(session: AsyncSession, key: str):
        return await BookMapper.to_detail_dto(session, key)