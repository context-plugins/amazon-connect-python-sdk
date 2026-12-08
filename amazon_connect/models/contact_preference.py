from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_type import ContactTypeOrStr


class ContactPreference(SdkBaseModel):
    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """A searchable, unique identifier of a customer profile."""

    key_value: Optional[str] = Field(default=UNSET, alias="KeyValue")
    """The key value used to look up profile based off the keyName."""

    profile_id: Optional[str] = Field(default=UNSET, alias="ProfileId")
    """The unique identifier of a customer profile."""

    contact_type: Optional[ContactTypeOrStr] = Field(default=UNSET, alias="ContactType")
    """The contact type used for engagement. For example: HomePhoneNumber, PersonalEmailAddress."""


class ContactPreferenceDict(TypedDict):
    key_name: NotRequired[str]
    key_value: NotRequired[str]
    profile_id: NotRequired[str]
    contact_type: NotRequired[ContactTypeOrStr]
