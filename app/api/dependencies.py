from typing import Annotated
from fastapi import Depends

from app.database import async_session_maker
from app.utils.db_manager import DB_Manager


def get_db_manager():
    """
    Создаёт экземпляр DB_Manager с фабрикой асинхронных сессий.
    Это связывает менеджер БД с sessionmaker для доступа к репозиториям.
    """
    return DB_Manager(session_factory=async_session_maker)


async def get_db():
    async with get_db_manager() as db:
        yield db


DBDep = Annotated[DB_Manager, Depends(get_db)]


# # Ниже готовая наработка для пагинации, раскомментируйте при необходимости
# class PaginationParams(BaseModel):
#     page: Annotated[int | None, Query(1, ge=1)]
#     per_page: Annotated[int | None, Query(None, ge=1, lt=30)]

# PaginationDep = Annotated[PaginationParams, Depends()]
