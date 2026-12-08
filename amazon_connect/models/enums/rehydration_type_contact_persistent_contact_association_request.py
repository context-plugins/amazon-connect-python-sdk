from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RehydrationTypeContactPersistentContactAssociationRequest(str, Enum):
    """The contactId chosen for rehydration depends on the type chosen. ENTIRE_PAST_SESSION: Rehydrates a chat from the
    most recently terminated past chat contact of the specified past ended chat session. To use this type, provide the
    initialContactId of the past ended chat session in the sourceContactId field. In this type, Connect Customer
    determines what the most recent chat contact on the past ended chat session and uses it to start a persistent chat.
    FROM_SEGMENT: Rehydrates a chat from the specified past chat contact provided in the sourceContactId field. The
    actual contactId used for rehydrati"""

    ENTIRE_PAST_SESSION = "ENTIRE_PAST_SESSION"
    FROM_SEGMENT = "FROM_SEGMENT"

    __str__ = str.__str__


RehydrationTypeContactPersistentContactAssociationRequestOrStr: TypeAlias = Annotated[
    RehydrationTypeContactPersistentContactAssociationRequest | str,
    open_enum_validator(RehydrationTypeContactPersistentContactAssociationRequest),
]
