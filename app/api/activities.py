from fastapi import APIRouter, HTTPException, status

from app.api.dependencies import DBDep
from app.exceptions import (
    DataBaseIntegrityException,
    ObjectNotFoundException,
    ValidationException,
)
from app.schemas.activities import ActivityBase, ActivityRead, ActivityWithOrganizations


router = APIRouter(prefix="/activities", tags=["Activities"])


@router.get(
    "/",
    summary="Получение списка всех видов деятельности",
    description="Возвращает полный список всех видов деятельности.",
)
async def get_all_activities(db: DBDep):
    activities = await db.activities.get_all()
    return activities


@router.post(
    "/",
    summary="Создание нового вида деятельности",
    description=(
        "Добавляет новый вид деятельности в базу данных. "
        "Для создания корневого вида деятельности, передавайте только `name` ! "
        "Если переданные данные невалидны, возвращается ошибка 400. "
    ),
    response_model=ActivityRead,
    status_code=status.HTTP_201_CREATED,
    responses={
        400: {
            "description": "Ошибка валидации данных",
            "content": {
                "application/json": {"example": {"detail": "Ошибка валидации данных"}}
            },
        },
    },
)
async def create_activity(data: ActivityBase, db: DBDep):
    try:
        activity = await db.activities.add(data)
    except ValidationException:
        raise HTTPException(status_code=400, detail="Ошибка валидации данных")
    except DataBaseIntegrityException:
        raise HTTPException(
            status_code=400, detail="Неизвестная ошибка добавления объекта"
        )
    else:
        await db.commit()
        return activity


@router.get(
    "/{activity_id}/organizations",
    summary="Получение организаций по виду деятельности (включая дочерние виды)",
    description=(
        "Возвращает список организаций, связанных с заданным видом деятельности, включая дочерние виды. "
        "Если вид деятельности не найден — возвращается ошибка 404."
    ),
    response_model=ActivityWithOrganizations,
    responses={
        404: {"description": "Вид деятельности с указанным ID не найден"},
    },
)
async def get_organizations_by_activity(
    activity_id: int,
    db: DBDep,
):
    try:
        organizations = await db.activities.get_organizations_by_activity(activity_id)
    except ObjectNotFoundException as ex:
        raise HTTPException(status_code=404, detail=ex.detail)
    return organizations


# # Раскомментируйте при необходимости
# @router.delete(
#     "/{activity_id}",
#     summary="Удаление вида деятельности",
#     description="Удаляет вид деятельности по ID. Если вид деятельности не найден — возвращается 404.",
#     status_code=status.HTTP_200_OK,
#     responses={
#         404: {"description": "Вид деятельности с указанным ID не найден"},
#     }
# )
# async def delete_hotel(activity_id: int, db: DBDep) -> None:
#     try:
#         await db.activities.delete(id = activity_id)
#     except ObjectNotFoundException as ex:
#         raise HTTPException(status_code=404, detail=ex.detail)
#     else:
#         await db.commit()
#     return {"status": "OK"}
