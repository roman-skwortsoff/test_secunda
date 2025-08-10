from geoalchemy2 import Geography
from geoalchemy2.shape import from_shape
from geoalchemy2.functions import ST_DWithin
from shapely.geometry import Point
from sqlalchemy import cast, func, insert, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import selectinload

from app.exceptions import (
    ObjectNotFoundException,
    DataBaseIntegrityException,
    ObjectAlreadyExistException,
)
from app.models.building import BuildingORM
from app.repositories.base import BaseReposirory
from app.schemas.buildings import BuildingBase, BuildingRead, BuildingWithOrganizations
from app.schemas.references import BuildingBrief


class BuildingRepository(BaseReposirory):
    model = BuildingORM
    schema = BuildingBrief

    async def get_with_organizations(self, building_id: int):
        query = (
            select(BuildingORM)
            .options(selectinload(BuildingORM.organizations))
            .filter(BuildingORM.id == building_id)
        )
        result = await self.session.execute(query)
        model = result.scalars().first()

        if not model:
            raise ObjectNotFoundException

        return BuildingWithOrganizations.model_validate(model)

    async def get_in_radius(self, lat: float, lon: float, radius_meters: float):
        point = func.ST_SetSRID(func.ST_MakePoint(lon, lat), 4326)

        query = select(self.model).filter(
            ST_DWithin(self.model.location, point, radius_meters)
        )
        result = await self.session.execute(query)
        models = result.scalars().all()

        return [self.schema.model_validate(m) for m in models]

    async def get_in_bbox(
        self, min_lat: float, min_lon: float, max_lat: float, max_lon: float
    ):
        bbox = func.ST_MakeEnvelope(min_lon, min_lat, max_lon, max_lat, 4326)
        # Приводим geography -> geometry для совместимости типов
        building_geom = cast(self.model.location, Geography)

        query = select(self.model).filter(func.ST_Intersects(building_geom, bbox))
        result = await self.session.execute(query)
        models = result.scalars().all()

        return [self.schema.model_validate(m) for m in models]

    async def add(self, data: BuildingBase):
        point = Point(data.location[1], data.location[0])
        geo_location = from_shape(point, srid=4326)

        stmt = (
            insert(BuildingORM)
            .values(address=data.address, location=geo_location)
            .returning(BuildingORM)
        )
        try:
            result = await self.session.execute(stmt)

        except IntegrityError as ex:
            if hasattr(ex.orig, "pgcode") and ex.orig.pgcode == "23505":
                raise ObjectAlreadyExistException from ex
            raise DataBaseIntegrityException from ex

        else:
            model = result.scalars().one()

        return BuildingRead.model_validate(model)
