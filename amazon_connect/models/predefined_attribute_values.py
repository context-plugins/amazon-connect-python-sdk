from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PredefinedAttributeValues(SdkBaseModel):
    """Exactly one member is set."""

    string_list: Optional[list[str]] = Field(default=UNSET, alias="StringList")
    """Predefined attribute values of type string list."""


class PredefinedAttributeValuesDict(TypedDict):
    string_list: NotRequired[list[str]]
