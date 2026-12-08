from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApi(str, Enum):
    VOICE_ID_DESCRIBE_SPEAKER_ENROLLMENT_JOB = "VoiceID.DescribeSpeakerEnrollmentJob"

    __str__ = str.__str__


XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApi | str,
    open_enum_validator(XAmzTargetAmazonConnectServiceSpeakerEnrollmentJobApi),
]
