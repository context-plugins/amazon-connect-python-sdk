from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PrimaryAttributeValueFilter(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The filter's attribute name."""

    values: list[str] = Field(alias="Values")
    """The filter's values."""


class PrimaryAttributeValueFilterDict(TypedDict):
    attribute_name: str
    values: list[str]
