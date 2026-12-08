from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProfileQueryFailures(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The profile id the failure belongs to."""

    message: str = Field(alias="Message")
    """A message describing the failure."""

    status: Optional[int] = Field(default=UNSET, alias="Status")
    """The status describing the failure."""


class ProfileQueryFailuresDict(TypedDict):
    profile_id: str
    message: str
    status: NotRequired[int]
