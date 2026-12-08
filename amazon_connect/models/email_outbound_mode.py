from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailOutboundMode(SdkBaseModel):
    """Exactly one member is set."""

    agentless: Optional[dict[str, Any]] = UNSET


class EmailOutboundModeDict(TypedDict):
    agentless: NotRequired[dict[str, Any]]
