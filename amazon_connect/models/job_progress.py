from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobProgress(SdkBaseModel):
    percent_complete: Optional[int] = Field(default=UNSET, alias="PercentComplete")
    """Shows the completed percentage of enrollment or registration requests listed in the input file."""


class JobProgressDict(TypedDict):
    percent_complete: NotRequired[int]
