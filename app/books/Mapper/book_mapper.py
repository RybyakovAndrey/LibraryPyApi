from app.books.models.DTO.book_short import BookShortDTO
from app.books.models.DTO.book_details import BookDetailsDTO

from app.books.Mapper.author_mapper import AuthorMapper
from app.books.repositories.author_repository import AuthorRepository
from app.books.repositories.book_repository import BookRepository

from app.database.db import AsyncSession

class BookMapper:

    @staticmethod
    async def to_short_dto(session: AsyncSession, key: str) -> BookShortDTO:
        from app.books.repositories.book_repository import BookRepository
        from app.books.repositories.author_repository import AuthorRepository

        book = await BookRepository.get_book_by_key(session, key)
        authors = await AuthorRepository.get_authors_by_book_key(session, key)

        authors_short = []
        for author in authors:
            author_short = await AuthorMapper.to_short_dto(session, author.key)
            authors_short.append(author_short)

        book_short = BookShortDTO(
            key=key,
            title=book.title,
            authors=authors_short
        )

        return book_short

    @staticmethod
    async def to_detail_dto(session: AsyncSession, key: str) -> BookDetailsDTO:
        authors = await AuthorRepository.get_authors_by_book_key(session, key)
        subjects = await BookRepository.get_subject_by_book(session, key)
        book = await BookRepository.get_book_by_key(session, key)

        authors_short = []

        for author in authors:
            authors_short.append(AuthorMapper.to_short_dto(session, author))

        book_details = BookDetailsDTO(
            key = key,
            title = book.title,
            first_publish_year = book.first_publish_date,
            description = book.description,
            authors = authors_short,
            subjects = subjects
        )

        return book_details