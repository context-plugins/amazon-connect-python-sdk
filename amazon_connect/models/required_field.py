from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RequiredField(SdkBaseModel):
    field_id: str = Field(alias="fieldId")
    """Unique identifier of a field."""


class RequiredFieldDict(TypedDict):
    field_id: str
