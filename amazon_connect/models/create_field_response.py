from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateFieldResponse(SdkBaseModel):
    field_id: str = Field(alias="fieldId")
    """The unique identifier of a field."""

    field_arn: str = Field(alias="fieldArn")
    """The Amazon Resource Name (ARN) of the field."""


class CreateFieldResponseDict(TypedDict):
    field_id: str
    field_arn: str
