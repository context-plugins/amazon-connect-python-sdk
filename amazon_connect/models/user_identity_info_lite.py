from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserIdentityInfoLite(SdkBaseModel):
    first_name: Optional[str] = Field(default=UNSET, alias="FirstName")
    """The user's first name."""

    last_name: Optional[str] = Field(default=UNSET, alias="LastName")
    """The user's last name."""


class UserIdentityInfoLiteDict(TypedDict):
    first_name: NotRequired[str]
    last_name: NotRequired[str]
