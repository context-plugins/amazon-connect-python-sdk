from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SlaFilter(SdkBaseModel):
    name: Optional[str] = UNSET
    """Name of an SLA."""

    status: Optional[str] = UNSET
    """Status of an SLA."""


class SlaFilterDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[str]
