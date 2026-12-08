from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailRecipient(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """Address of the email recipient."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """Display name of the email recipient."""


class EmailRecipientDict(TypedDict):
    address: NotRequired[str]
    display_name: NotRequired[str]
