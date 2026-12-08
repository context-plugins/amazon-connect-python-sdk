from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceOperationsApi(str, Enum):
    VOICE_ID_EVALUATE_SESSION = "VoiceID.EvaluateSession"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceOperationsApi | str, open_enum_validator(XAmzTargetAmazonConnectServiceOperationsApi)
]
