from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SuccessfulRequest(SdkBaseModel):
    request_identifier: Optional[str] = Field(default=UNSET, alias="RequestIdentifier")
    """Request identifier provided in the API call in the ContactDataRequest to create a contact."""

    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The contactId of the contact that was created successfully."""


class SuccessfulRequestDict(TypedDict):
    request_identifier: NotRequired[str]
    contact_id: NotRequired[str]
