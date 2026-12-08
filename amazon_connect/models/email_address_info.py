from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailAddressInfo(SdkBaseModel):
    email_address: str = Field(alias="EmailAddress")
    """The email address, including the domain."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name of email address."""


class EmailAddressInfoDict(TypedDict):
    email_address: str
    display_name: NotRequired[str]
