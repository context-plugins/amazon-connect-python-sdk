from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AfterContactWorkConfig(SdkBaseModel):
    after_contact_work_time_limit: Optional[int] = Field(default=UNSET, alias="AfterContactWorkTimeLimit")
    """The ACW timeout duration in seconds. Minimum: 1 second. Maximum: 2,000,000 seconds (24 days). Enter 0 for
    indefinite ACW time."""


class AfterContactWorkConfigDict(TypedDict):
    after_contact_work_time_limit: NotRequired[int]
