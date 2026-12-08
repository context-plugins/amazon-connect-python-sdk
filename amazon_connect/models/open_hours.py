from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpenHours(SdkBaseModel):
    """Exactly one member is set."""

    daily_hours: Optional[dict[str, Any]] = Field(default=UNSET, alias="dailyHours")


class OpenHoursDict(TypedDict):
    daily_hours: NotRequired[dict[str, Any]]
