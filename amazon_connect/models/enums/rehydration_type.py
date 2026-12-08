from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RehydrationType(str, Enum):
    """The contactId that is used for rehydration depends on the rehydration type. RehydrationType is required for
    persistent chat. ENTIRE_PAST_SESSION: Rehydrates a chat from the most recently terminated past chat contact of the
    specified past ended chat session. To use this type, provide the initialContactId of the past ended chat session in
    the sourceContactId field. In this type, Connect Customer determines the most recent chat contact on the specified
    chat session that has ended, and uses it to start a persistent chat. FROM_SEGMENT: Rehydrates a chat from the past
    chat contact that is specified"""

    ENTIRE_PAST_SESSION = "ENTIRE_PAST_SESSION"
    FROM_SEGMENT = "FROM_SEGMENT"

    __str__ = str.__str__


RehydrationTypeOrStr: TypeAlias = Annotated[RehydrationType | str, open_enum_validator(RehydrationType)]
