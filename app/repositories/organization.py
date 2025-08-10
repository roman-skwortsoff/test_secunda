from geoalchemy2 import Geometry
from geoalchemy2.functions import ST_DWithin
from sqlalchemy import func, insert, select, cast
from sqlalchemy.exc import NoResultFound, IntegrityError
from sqlalchemy.orm import selectinload

from app.exceptions import (
    ObjectNotFoundException,
    DataBaseIntegrityException,
    ObjectAlreadyExistException,
)
from app.models.building import BuildingORM
from app.models.organization import OrganizationORM, organization_activities
from app.models.phone import PhoneNumberORM
from app.repositories.base import BaseReposirory
from app.schemas.organizations import OrganizationCreate, OrganizationRead
from app.schemas.references import OrganizationBrief


class OrganizationRepository(BaseReposirory):
    model = OrganizationORM
    schema = OrganizationBrief

    async def get_all_with_title(self, search):
        if search:
            return await self.get_filtered(self.model.name.ilike(f"%{search}%"))
        else:
            return await self.get_all()

    async def get_organizations_in_radius(
        self, lat: float, lon: float, radius_meters: float
    ):
        point = func.ST_SetSRID(func.ST_MakePoint(lon, lat), 4326)

        query = (
            select(self.model)
            .join(self.model.building)
            .filter(ST_DWithin(BuildingORM.location, point, radius_meters))
        )
        result = await self.session.execute(query)
        models = result.scalars().all()

        return [self.schema.model_validate(m) for m in models]

    async def get_organizations_in_bbox(
        self, min_lat: float, min_lon: float, max_lat: float, max_lon: float
    ):
        bbox = func.ST_MakeEnvelope(min_lon, min_lat, max_lon, max_lat, 4326)
        # Приводим geography -> geometry для совместимости типов
        building_geom = cast(BuildingORM.location, Geometry(srid=4326))

        query = (
            select(self.model)
            .join(self.model.building)
            .filter(func.ST_Intersects(building_geom, bbox))
        )
        result = await self.session.execute(query)
        models = result.scalars().all()

        return [self.schema.model_validate(m) for m in models]

    async def get_one(self, **filter_by):
        query = (
            select(self.model)
            .options(
                selectinload(self.model.building),
                selectinload(self.model.phones),
                selectinload(self.model.activities),
            )
            .filter_by(**filter_by)
        )
        result = await self.session.execute(query)

        try:
            model = result.scalar_one()
        except NoResultFound:
            raise ObjectNotFoundException

        return OrganizationRead.model_validate(model)

    async def add(self, data: OrganizationCreate):
        """
        Добавляет новую организацию вместе с телефонами и видами деятельности.
        """
        try:
            org_data = data.model_dump(exclude={"phones", "activities_ids"})
            result = await self.session.execute(
                insert(self.model).values(**org_data).returning(self.model)
            )
            organization = result.scalar_one()

            if data.phones:
                phone_values = [
                    {"organization_id": organization.id, **phone.model_dump()}
                    for phone in data.phones
                ]
                await self.session.execute(insert(PhoneNumberORM).values(phone_values))

            if data.activities_ids:
                association_values = [
                    {"organization_id": organization.id, "activity_id": act_id}
                    for act_id in data.activities_ids
                ]
                await self.session.execute(
                    insert(organization_activities).values(association_values)
                )
        except IntegrityError as ex:
            if hasattr(ex.orig, "pgcode") and ex.orig.pgcode == "23505":
                raise ObjectAlreadyExistException from ex
            raise DataBaseIntegrityException from ex

        return {"status": "ok"}
