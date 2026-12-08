from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rehydration_type_contact_persistent_contact_association_request import (
    RehydrationTypeContactPersistentContactAssociationRequestOrStr,
)


class ContactPersistentContactAssociationRequest(SdkBaseModel):
    rehydration_type: RehydrationTypeContactPersistentContactAssociationRequestOrStr = Field(alias="RehydrationType")
    """The contactId chosen for rehydration depends on the type chosen. ENTIRE_PAST_SESSION: Rehydrates a chat from the
    most recently terminated past chat contact of the specified past ended chat session. To use this type, provide the
    initialContactId of the past ended chat session in the sourceContactId field. In this type, Connect Customer
    determines what the most recent chat contact on the past ended chat session and uses it to start a persistent chat.
    FROM_SEGMENT: Rehydrates a chat from the specified past chat contact provided in the sourceContactId field. The
    actual contactId used for rehydrati"""

    source_contact_id: str = Field(alias="SourceContactId")
    """The contactId from which a persistent chat session must be started."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactPersistentContactAssociationRequestDict(TypedDict):
    rehydration_type: RehydrationTypeContactPersistentContactAssociationRequestOrStr
    source_contact_id: str
    client_token: NotRequired[str]
