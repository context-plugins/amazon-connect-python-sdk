from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldItem(SdkBaseModel):
    id: str
    """Unique identifier of a field."""


class FieldItemDict(TypedDict):
    id: str
