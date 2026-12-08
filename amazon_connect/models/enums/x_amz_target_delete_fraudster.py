from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteFraudster(str, Enum):
    VOICE_ID_DELETE_FRAUDSTER = "VoiceID.DeleteFraudster"

    __str__ = str.__str__


XAmzTargetDeleteFraudsterOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteFraudster | str, open_enum_validator(XAmzTargetDeleteFraudster)
]
