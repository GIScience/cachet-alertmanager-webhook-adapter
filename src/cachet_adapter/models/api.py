from typing import Literal, Optional

from pydantic import BaseModel

from cachet_adapter.models import UtcDateTime
from cachet_adapter.models.database import ComponentGraphBase


class AdaptResponse(BaseModel):
    incident_ids: list[int]


class ScheduledIncident(BaseModel):
    id: str
    name: str
    message: str = 'Maintenance scheduled, expect reduced availability'
    scheduled_at: UtcDateTime
    completed_at: UtcDateTime
    components: Optional[dict[str, list[str]]] | Literal['all']


class ScheduleResponse(BaseModel):
    schedule_ids: list[int]


class ComponentGraphResponse(ComponentGraphBase):
    transitive: bool = False


type FlatComponentGraph = list[ComponentGraphBase | ComponentGraphResponse]

type NestedComponentGraph = dict[str, dict[str, FlatComponentGraph]]
