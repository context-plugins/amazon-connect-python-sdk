from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HoursOfOperationsDisassociateHoursRequest(SdkBaseModel):
    parent_hours_of_operation_ids: list[str] = Field(alias="ParentHoursOfOperationIds")
    """The Amazon Resource Names (ARNs) of the parent hours of operation resources to disassociate with the child hours
    of operation resource."""


class HoursOfOperationsDisassociateHoursRequestDict(TypedDict):
    parent_hours_of_operation_ids: list[str]
