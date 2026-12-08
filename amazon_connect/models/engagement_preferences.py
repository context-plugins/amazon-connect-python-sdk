from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_preference import ContactPreference, ContactPreferenceDict


class EngagementPreferences(SdkBaseModel):
    phone: Optional[list[ContactPreference]] = Field(default=UNSET, alias="Phone")
    """A list of phone-related contact preferences"""

    email: Optional[list[ContactPreference]] = Field(default=UNSET, alias="Email")
    """A list of email-related contact preferences"""


class EngagementPreferencesDict(TypedDict):
    phone: NotRequired[list[ContactPreferenceDict]]
    email: NotRequired[list[ContactPreferenceDict]]
