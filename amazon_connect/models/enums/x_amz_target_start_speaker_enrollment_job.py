from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartSpeakerEnrollmentJob(str, Enum):
    VOICE_ID_START_SPEAKER_ENROLLMENT_JOB = "VoiceID.StartSpeakerEnrollmentJob"

    __str__ = str.__str__


XAmzTargetStartSpeakerEnrollmentJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartSpeakerEnrollmentJob | str, open_enum_validator(XAmzTargetStartSpeakerEnrollmentJob)
]
