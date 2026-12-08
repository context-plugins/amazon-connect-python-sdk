from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateHoursOfOperationResponse(SdkBaseModel):
    hours_of_operation_id: Optional[str] = Field(default=UNSET, alias="HoursOfOperationId")
    """The identifier for the hours of operation."""

    hours_of_operation_arn: Optional[str] = Field(default=UNSET, alias="HoursOfOperationArn")
    """The Amazon Resource Name (ARN) for the hours of operation."""


class CreateHoursOfOperationResponseDict(TypedDict):
    hours_of_operation_id: NotRequired[str]
    hours_of_operation_arn: NotRequired[str]
