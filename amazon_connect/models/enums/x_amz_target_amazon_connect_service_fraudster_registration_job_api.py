from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApi(str, Enum):
    VOICE_ID_DESCRIBE_FRAUDSTER_REGISTRATION_JOB = "VoiceID.DescribeFraudsterRegistrationJob"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApi | str,
    open_enum_validator(XAmzTargetAmazonConnectServiceFraudsterRegistrationJobApi),
]
