from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSpeakerEnrollmentJobs(str, Enum):
    VOICE_ID_LIST_SPEAKER_ENROLLMENT_JOBS = "VoiceID.ListSpeakerEnrollmentJobs"

    __str__ = str.__str__


XAmzTargetListSpeakerEnrollmentJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListSpeakerEnrollmentJobs | str, open_enum_validator(XAmzTargetListSpeakerEnrollmentJobs)
]
