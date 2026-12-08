from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldOption(SdkBaseModel):
    name: str
    """FieldOptionName has max length 100 and disallows trailing spaces."""

    value: str
    """FieldOptionValue has max length 100 and must be alphanumeric with hyphens and underscores."""

    active: bool
    """Describes whether the FieldOption is active (displayed) or inactive."""


class FieldOptionDict(TypedDict):
    name: str
    value: str
    active: bool
