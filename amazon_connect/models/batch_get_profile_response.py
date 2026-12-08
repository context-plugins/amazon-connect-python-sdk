from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_profile_error import BatchGetProfileError, BatchGetProfileErrorDict
from .profile import Profile, ProfileDict


class BatchGetProfileResponse(SdkBaseModel):
    errors: Optional[list[BatchGetProfileError]] = Field(default=UNSET, alias="Errors")
    """For information about the errors that are common to all actions, see Common Errors."""

    profiles: Optional[list[Profile]] = Field(default=UNSET, alias="Profiles")
    """Array of Profile Objects."""


class BatchGetProfileResponseDict(TypedDict):
    errors: NotRequired[list[BatchGetProfileErrorDict]]
    profiles: NotRequired[list[ProfileDict]]
