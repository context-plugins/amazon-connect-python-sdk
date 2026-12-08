from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FieldIdentifier(SdkBaseModel):
    id: str
    """Unique identifier of a field."""


class FieldIdentifierDict(TypedDict):
    id: str
