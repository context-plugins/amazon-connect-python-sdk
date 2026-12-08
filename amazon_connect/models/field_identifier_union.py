from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldIdentifierUnion(SdkBaseModel):
    """Exactly one member is set."""

    id: Optional[str] = UNSET
    """The unique identifier of the field."""

    name: Optional[str] = UNSET
    """The name of the field."""


class FieldIdentifierUnionDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
