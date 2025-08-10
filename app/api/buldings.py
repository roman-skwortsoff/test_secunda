from fastapi import APIRouter, HTTPException, Query, status

from app.api.dependencies import DBDep
from app.exceptions import DataBaseIntegrityException, ObjectNotFoundException
from app.schemas.buildings import BuildingBase


router = APIRouter(prefix="/buildings", tags=["Buildings"])


@router.get(
    "/",
    summary="Список всех зданий",
    response_description="Список зданий в базе",
)
async def get_all_buildings(db: DBDep):
    buildings = await db.buildings.get_all()
    return buildings


@router.get(
    "/search_in_radius",
    summary="Здания в радиусе от точки",
    response_description="Список зданий, попавших в заданный радиус",
)
async def get_buildings_in_radius(
    db: DBDep,
    lat: float = Query(..., ge=-90, le=90, description="Широта центра поиска"),
    lon: float = Query(..., ge=-180, le=180, description="Долгота центра поиска"),
    radius: float = Query(..., gt=0, description="Радиус поиска в метрах"),
):
    return await db.buildings.get_in_radius(lat, lon, radius)


@router.get(
    "/search_in_bbox",
    summary="Здания в bbox",
    response_description="Список зданий в пределах прямоугольной области",
    responses={
        400: {"description": "Некорректные координаты bbox"},
    },
)
async def get_buildings_in_bbox(
    db: DBDep,
    min_lat: float = Query(..., ge=-90, le=90, description="Минимальная широта"),
    min_lon: float = Query(..., ge=-180, le=180, description="Минимальная долгота"),
    max_lat: float = Query(..., ge=-90, le=90, description="Максимальная широта"),
    max_lon: float = Query(..., ge=-180, le=180, description="Максимальная долгота"),
):
    if min_lat > max_lat or min_lon > max_lon:
        raise HTTPException(status_code=400, detail="Некорректные координаты bbox")
    return await db.buildings.get_in_bbox(min_lat, min_lon, max_lat, max_lon)


@router.get(
    "/{building_id}/organizations",
    summary="Здание с организациями",
    response_description="Данные здания с организациями внутри",
    responses={
        404: {"description": "Здание не найдено"},
    },
)
async def get_building_with_organizations(building_id: int, db: DBDep):
    try:
        building = await db.buildings.get_with_organizations(building_id)
    except ObjectNotFoundException:
        raise HTTPException(status_code=404, detail="Здание не найдено")
    return building


@router.post(
    "/",
    summary="Добавление нового здания",
    status_code=status.HTTP_201_CREATED,
    response_description="Добавленное здание",
    responses={
        400: {"description": "Ошибка при добавлении объекта в базу"},
    },
)
async def create_building(data: BuildingBase, db: DBDep):
    try:
        building = await db.buildings.add(data)
    except DataBaseIntegrityException:
        raise HTTPException(
            status_code=400, detail="Неизвестная ошибка добавления объекта"
        )
    else:
        await db.commit()
        return building
