from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PrimaryValue(SdkBaseModel):
    attribute_name: str = Field(alias="AttributeName")
    """The name of the primary attribute that this value belongs to."""

    value: str = Field(alias="Value")
    """The actual value for the primary attribute. Must be provided as a string regardless of the attribute's value
    type. Primary values cannot be expressions and must be explicitly specified."""


class PrimaryValueDict(TypedDict):
    attribute_name: str
    value: str
