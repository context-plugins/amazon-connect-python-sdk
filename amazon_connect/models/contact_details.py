from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactDetails(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the contact details."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Teh description of the contact details."""


class ContactDetailsDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
