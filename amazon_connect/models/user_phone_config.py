from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.phone_type_user_phone_config import PhoneTypeUserPhoneConfigOrStr


class UserPhoneConfig(SdkBaseModel):
    phone_type: Optional[PhoneTypeUserPhoneConfigOrStr] = Field(default=UNSET, alias="PhoneType")
    """The phone type."""

    auto_accept: Optional[bool] = Field(default=UNSET, alias="AutoAccept")
    """The Auto accept setting."""

    after_contact_work_time_limit: Optional[int] = Field(default=UNSET, alias="AfterContactWorkTimeLimit")
    """The After Call Work (ACW) timeout setting, in seconds. This parameter has a minimum value of 0 and a maximum
    value of 2,000,000 seconds (24 days). Enter 0 if you don't want to allocate a specific amount of ACW time. It
    essentially means an indefinite amount of time. When the conversation ends, ACW starts; the agent must choose Close
    contact to end ACW. When returned by a SearchUsers call, AfterContactWorkTimeLimit is returned in milliseconds."""

    desk_phone_number: Optional[str] = Field(default=UNSET, alias="DeskPhoneNumber")
    """The phone number for the user's desk phone."""

    persistent_connection: Optional[bool] = Field(default=UNSET, alias="PersistentConnection")
    """The persistent connection setting for the user."""


class UserPhoneConfigDict(TypedDict):
    phone_type: NotRequired[PhoneTypeUserPhoneConfigOrStr]
    auto_accept: NotRequired[bool]
    after_contact_work_time_limit: NotRequired[int]
    desk_phone_number: NotRequired[str]
    persistent_connection: NotRequired[bool]
