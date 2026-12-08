from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_id_filter import InstanceIdFilter, InstanceIdFilterDict


class CampaignFilters(SdkBaseModel):
    instance_id_filter: Optional[InstanceIdFilter] = Field(default=UNSET, alias="instanceIdFilter")


class CampaignFiltersDict(TypedDict):
    instance_id_filter: NotRequired[InstanceIdFilterDict]
