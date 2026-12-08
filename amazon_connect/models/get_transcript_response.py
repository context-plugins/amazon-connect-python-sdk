from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item import Item, ItemDict


class GetTranscriptResponse(SdkBaseModel):
    initial_contact_id: Optional[str] = Field(default=UNSET, alias="InitialContactId")
    """The initial contact ID for the contact."""

    transcript: Optional[list[Item]] = Field(default=UNSET, alias="Transcript")
    """The list of messages in the session."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token. Use the value returned previously in the next subsequent request to retrieve the next set
    of results."""


class GetTranscriptResponseDict(TypedDict):
    initial_contact_id: NotRequired[str]
    transcript: NotRequired[list[ItemDict]]
    next_token: NotRequired[str]
