from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParentHoursOfOperationConfig(SdkBaseModel):
    hours_of_operation_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationId")
    """The identifier for the hours of operation."""


class ParentHoursOfOperationConfigDict(TypedDict):
    hours_of_operation_id: NotRequired[str]
