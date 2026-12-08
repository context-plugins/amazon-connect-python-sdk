from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_type import AttributeTypeOrStr


class Attribute(SdkBaseModel):
    attribute_type: Optional[AttributeTypeOrStr] = Field(default=UNSET, alias="AttributeType")
    """The type of attribute."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the attribute."""


class AttributeDict(TypedDict):
    attribute_type: NotRequired[AttributeTypeOrStr]
    value: NotRequired[str]
