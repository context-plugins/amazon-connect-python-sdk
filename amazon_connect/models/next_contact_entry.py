from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_next_contact_entry import TypeNextContactEntryOrStr
from .next_contact_metadata import NextContactMetadata, NextContactMetadataDict


class NextContactEntry(SdkBaseModel):
    type_: Optional[TypeNextContactEntryOrStr] = Field(default=UNSET, alias="Type")
    """The type of the next contact entry."""

    next_contact_metadata: Optional[NextContactMetadata] = Field(default=UNSET, alias="NextContactMetadata")
    """Exactly one member is set."""


class NextContactEntryDict(TypedDict):
    type_: NotRequired[TypeNextContactEntryOrStr]
    next_contact_metadata: NotRequired[NextContactMetadataDict]
