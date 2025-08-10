from pydantic import BaseModel
from sqlalchemy import select

from app.exceptions import ObjectNotFoundException, ValidationException
from app.models.activity import ActivityORM
from app.repositories.base import BaseReposirory
from app.schemas.activities import ActivityRead, ActivityWithOrganizations

from app.models.organization import OrganizationORM


class ActivityRepository(BaseReposirory):
    model = ActivityORM
    schema = ActivityRead
    MAX_DEPTH = 3  # максимально допустимая глубина вложенности

    async def add(self, data: BaseModel):
        """
        Добавляет новый вид деятельности, вызывая родительский add,
        сначала проверяет, что глубина вложенности не превышает MAX_DEPTH.
        """
        if getattr(data, "parent_id", None):
            depth = await self._get_parent_depth(data.parent_id)
            if depth >= self.MAX_DEPTH:
                raise ValidationException

        return await super().add(data)

    async def _get_parent_depth(self, parent_id: int) -> int:
        """
        Возвращает глубину вложенности для указанного родителя.
        """
        depth = 1
        current_id = parent_id

        while current_id:
            parent = await self.session.get(ActivityORM, current_id)
            if not parent or not parent.parent_id:
                break
            current_id = parent.parent_id
            depth += 1

        return depth

    async def get_all_descendant_ids(self, activity_id: int) -> set[int]:
        """
        Возвращает множество ID всех потомков указанной деятельности.
        """
        ids = set()

        async def recurse(id_):
            if id_ in ids:
                return
            ids.add(id_)
            query = select(self.model.id).filter(self.model.parent_id == id_)
            result = await self.session.execute(query)
            children = result.scalars().all()
            for child_id in children:
                await recurse(child_id)

        await recurse(activity_id)

        return ids

    async def get_organizations_by_activity(self, activity_id: int):
        """
        Возвращает организации, связанные с деятельностью и её потомками.
        """
        activity_query = select(self.model).filter(self.model.id == activity_id)
        result = await self.session.execute(activity_query)
        activity = result.scalars().first()

        if not activity:
            raise ObjectNotFoundException

        descendant_ids = await self.get_all_descendant_ids(activity_id)
        descendant_ids.add(activity_id)

        org_query = (
            select(OrganizationORM.id, OrganizationORM.name)
            .join(OrganizationORM.activities)
            .filter(ActivityORM.id.in_(descendant_ids))
            .distinct()
        )
        result = await self.session.execute(org_query)

        data = {
            "activity_id": activity.id,
            "activity_name": activity.name,
            "organizations": [
                {"id": org_id, "name": org_name} for org_id, org_name in result.all()
            ],
        }

        return ActivityWithOrganizations.model_validate(data)
