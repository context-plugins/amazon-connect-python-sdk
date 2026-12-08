from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationEnum(SdkBaseModel):
    strict: Optional[bool] = Field(default=UNSET, alias="Strict")
    """Boolean that defaults to false. When true, only values specified in the enum list are allowed. When false, custom
    values beyond the enumerated list are permitted."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """A list of predefined values that are allowed for this attribute. These values are always permitted regardless of
    the Strict setting."""


class ValidationEnumDict(TypedDict):
    strict: NotRequired[bool]
    values: NotRequired[list[str]]
