from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parent_hours_of_operation_config import ParentHoursOfOperationConfig, ParentHoursOfOperationConfigDict


class HoursOfOperationsAssociateHoursRequest(SdkBaseModel):
    parent_hours_of_operation_configs: list[ParentHoursOfOperationConfig] = Field(alias="ParentHoursOfOperationConfigs")
    """The Amazon Resource Names (ARNs) of the parent hours of operation resources to associate with the child hours of
    operation resource."""


class HoursOfOperationsAssociateHoursRequestDict(TypedDict):
    parent_hours_of_operation_configs: list[ParentHoursOfOperationConfigDict]
