from typing import Optional
from fastapi import HTTPException, Query, APIRouter
from fastapi_cache.decorator import cache

from app.api.dependencies import DBDep
from app.exceptions import DataBaseIntegrityException, ObjectNotFoundException
from app.schemas.organizations import OrganizationCreate


router = APIRouter(prefix="/organization", tags=["Организации"])


@cache(expire=60)
@router.get(
    "/",
    summary="Получение списка организаций",
    description="Возвращает список всех организаций, с возможностью фильтрации по названию через параметр `search`.",
)
async def list_organizations(
    db: DBDep,
    search: Optional[str] = Query(
        None, description="Название организации для поиска (частичное совпадение)"
    ),
):
    return await db.organizations.get_all_with_title(search)


@router.get(
    "/search_in_radius",
    summary="Поиск организаций в радиусе",
    description="Возвращает список организаций, расположенных в радиусе (в метрах) от заданных координат (широта и долгота).",
)
async def get_organizations_in_radius(
    db: DBDep,
    lat: float = Query(..., ge=-90, le=90, description="Широта центра поиска"),
    lon: float = Query(..., ge=-180, le=180, description="Долгота центра поиска"),
    radius: float = Query(..., gt=0, description="Радиус поиска в метрах"),
):
    return await db.organizations.get_organizations_in_radius(lat, lon, radius)


@router.get(
    "/search_in_bbox",
    summary="Поиск организаций в ограничивающем прямоугольнике (bbox)",
    description="Возвращает список организаций, расположенных внутри прямоугольной области, заданной координатами двух противоположных углов (bbox).",
)
async def organizations_in_bbox(
    db: DBDep,
    min_lat: float = Query(
        ..., ge=-90, le=90, description="Минимальная широта (южная граница)"
    ),
    min_lon: float = Query(
        ..., ge=-180, le=180, description="Минимальная долгота (западная граница)"
    ),
    max_lat: float = Query(
        ..., ge=-90, le=90, description="Максимальная широта (северная граница)"
    ),
    max_lon: float = Query(
        ..., ge=-180, le=180, description="Максимальная долгота (восточная граница)"
    ),
):
    if min_lat > max_lat or min_lon > max_lon:
        raise HTTPException(status_code=400, detail="Некорректные координаты bbox")
    return await db.organizations.get_organizations_in_bbox(
        min_lat, min_lon, max_lat, max_lon
    )


@router.get(
    "/{organization_id}",
    summary="Получение информации об организации по ID",
    description="Возвращает детальную информацию по конкретной организации, указанной через ID.",
    responses={404: {"description": "Организация не найдена"}},
)
async def get_organization(
    organization_id: int,
    db: DBDep,
):
    try:
        return await db.organizations.get_one(id=organization_id)
    except ObjectNotFoundException:
        raise HTTPException(status_code=404, detail="Организация не найдена")


@router.post(
    "/",
    summary="Добавление новой организации",
    description="Создаёт новую организацию с переданными данными.",
    responses={
        400: {"description": "Неизвестная ошибка добавления объекта"},
    },
)
async def create_organization(organization_data: OrganizationCreate, db: DBDep):
    try:
        result = await db.organizations.add(organization_data)
    except DataBaseIntegrityException:
        raise HTTPException(
            status_code=400, detail="Неизвестная ошибка добавления объекта"
        )
    else:
        await db.commit()
        return result
