from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartFraudsterRegistrationJob(str, Enum):
    VOICE_ID_START_FRAUDSTER_REGISTRATION_JOB = "VoiceID.StartFraudsterRegistrationJob"

    __str__ = str.__str__


XAmzTargetStartFraudsterRegistrationJobOrStr: TypeAlias = Annotated[
    XAmzTargetStartFraudsterRegistrationJob | str, open_enum_validator(XAmzTargetStartFraudsterRegistrationJob)
]
