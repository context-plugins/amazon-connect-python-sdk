from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ListObjectTypeAttributeValuesItem(SdkBaseModel):
    value: str = Field(alias="Value")
    """The actual value of the object type attribute."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """The timestamp of when the object type attribute value was most recently updated."""


class ListObjectTypeAttributeValuesItemDict(TypedDict):
    value: str
    last_updated_at: RFC3339DateTime
