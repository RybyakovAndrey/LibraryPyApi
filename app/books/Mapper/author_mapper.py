from sqlmodel.ext.asyncio.session import AsyncSession

from app.books.models.DTO.author_short import AuthorShortDTO
from app.books.models.author import Author


class AuthorMapper:
    @staticmethod
    async def to_short_dto(session: AsyncSession, author: Author) -> AuthorShortDTO:

        author_short = AuthorShortDTO(
            key=author.key,
            name=author.name
        )

        return author_short