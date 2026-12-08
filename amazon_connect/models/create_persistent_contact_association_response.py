from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePersistentContactAssociationResponse(SdkBaseModel):
    continued_from_contact_id: Optional[str] = Field(default=UNSET, alias="ContinuedFromContactId")
    """The contactId from which a persistent chat session is started. This field is populated only for persistent
    chat."""


class CreatePersistentContactAssociationResponseDict(TypedDict):
    continued_from_contact_id: NotRequired[str]
