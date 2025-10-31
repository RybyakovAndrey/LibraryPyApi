from typing import Optional, List
from sqlmodel import SQLModel, Field

from app.books.models.DTO.author_short import AuthorShortDTO
from app.books.models.author import Author


class BookShortDTO(SQLModel):
    key: str
    title: str
    authors: List[AuthorShortDTO] = []