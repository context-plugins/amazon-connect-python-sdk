from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsersContactRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact."""


class UsersContactRequestDict(TypedDict):
    contact_id: str
