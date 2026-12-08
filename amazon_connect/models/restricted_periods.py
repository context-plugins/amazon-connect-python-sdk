from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .restricted_period import RestrictedPeriod, RestrictedPeriodDict


class RestrictedPeriods(SdkBaseModel):
    """Exactly one member is set."""

    restricted_period_list: Optional[list[RestrictedPeriod]] = Field(default=UNSET, alias="restrictedPeriodList")


class RestrictedPeriodsDict(TypedDict):
    restricted_period_list: NotRequired[list[RestrictedPeriodDict]]
