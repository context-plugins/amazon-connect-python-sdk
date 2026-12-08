from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestrictedPeriod(SdkBaseModel):
    name: Optional[str] = UNSET
    start_date: str = Field(alias="startDate")
    end_date: str = Field(alias="endDate")


class RestrictedPeriodDict(TypedDict):
    name: NotRequired[str]
    start_date: str
    end_date: str
