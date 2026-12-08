from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactsAssociateUserRequest(SdkBaseModel):
    user_id: str = Field(alias="UserId")
    """The identifier for the user. This can be the ID or the ARN of the user."""


class ContactsAssociateUserRequestDict(TypedDict):
    user_id: str
