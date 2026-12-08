from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateFraudster(str, Enum):
    VOICE_ID_DISASSOCIATE_FRAUDSTER = "VoiceID.DisassociateFraudster"

    __str__ = str.__str__


XAmzTargetDisassociateFraudsterOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateFraudster | str, open_enum_validator(XAmzTargetDisassociateFraudster)
]
