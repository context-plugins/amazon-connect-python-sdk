from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFraudsters(str, Enum):
    VOICE_ID_LIST_FRAUDSTERS = "VoiceID.ListFraudsters"

    __str__ = str.__str__


XAmzTargetListFraudstersOrStr: TypeAlias = Annotated[
    XAmzTargetListFraudsters | str, open_enum_validator(XAmzTargetListFraudsters)
]
