from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListFraudsterRegistrationJobs(str, Enum):
    VOICE_ID_LIST_FRAUDSTER_REGISTRATION_JOBS = "VoiceID.ListFraudsterRegistrationJobs"

    __str__ = str.__str__


XAmzTargetListFraudsterRegistrationJobsOrStr: TypeAlias = Annotated[
    XAmzTargetListFraudsterRegistrationJobs | str, open_enum_validator(XAmzTargetListFraudsterRegistrationJobs)
]
