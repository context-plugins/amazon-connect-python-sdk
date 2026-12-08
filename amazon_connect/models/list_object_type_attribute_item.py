from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ListObjectTypeAttributeItem(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """Name of the attribute."""

    last_updated_at: RFC3339DateTime = Field(alias="LastUpdatedAt")
    """When the attribute was last updated."""


class ListObjectTypeAttributeItemDict(TypedDict):
    attribute_name: str
    last_updated_at: RFC3339DateTime
