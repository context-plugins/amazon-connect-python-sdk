from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueuesHoursOfOperationRequest(SdkBaseModel):
    hours_of_operation_id: str = Field(alias="HoursOfOperationId")
    """The identifier for the hours of operation."""


class QueuesHoursOfOperationRequestDict(TypedDict):
    hours_of_operation_id: str
