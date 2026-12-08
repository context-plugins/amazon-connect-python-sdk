from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFraudster(str, Enum):
    VOICE_ID_DESCRIBE_FRAUDSTER = "VoiceID.DescribeFraudster"

    __str__ = str.__str__


XAmzTargetDescribeFraudsterOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFraudster | str, open_enum_validator(XAmzTargetDescribeFraudster)
]
