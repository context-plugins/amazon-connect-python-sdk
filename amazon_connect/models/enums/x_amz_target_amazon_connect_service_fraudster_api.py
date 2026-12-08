from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceFraudsterApi(str, Enum):
    VOICE_ID_ASSOCIATE_FRAUDSTER = "VoiceID.AssociateFraudster"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceFraudsterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceFraudsterApi | str, open_enum_validator(XAmzTargetAmazonConnectServiceFraudsterApi)
]
