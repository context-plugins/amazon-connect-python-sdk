from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_type import AccessTypeOrStr


class PrimaryAttributeValue(SdkBaseModel):
    access_type: Optional[AccessTypeOrStr] = Field(default=UNSET, alias="AccessType")
    """The value's access type."""

    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The value's attribute name."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The value's values."""


class PrimaryAttributeValueDict(TypedDict):
    access_type: NotRequired[AccessTypeOrStr]
    attribute_name: NotRequired[str]
    values: NotRequired[list[str]]
