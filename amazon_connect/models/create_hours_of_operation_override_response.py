from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateHoursOfOperationOverrideResponse(SdkBaseModel):
    hours_of_operation_override_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationOverrideId")
    """The identifier for the hours of operation override."""


class CreateHoursOfOperationOverrideResponseDict(TypedDict):
    hours_of_operation_override_id: NotRequired[str]
