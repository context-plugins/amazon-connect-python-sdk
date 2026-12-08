from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrimaryValueResponse(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The value's attribute name."""

    attribute_id: Optional[str] = Field(default=UNSET, alias="AttributeId")
    """The value's attribute ID."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value's value."""


class PrimaryValueResponseDict(TypedDict):
    attribute_name: NotRequired[str]
    attribute_id: NotRequired[str]
    value: NotRequired[str]
