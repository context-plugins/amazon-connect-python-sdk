from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnsweringMachineDetectionStatus(str, Enum):
    """Indicates how an outbound campaign call is actually disposed if the contact is connected to Connect Customer."""

    ANSWERED = "ANSWERED"
    UNDETECTED = "UNDETECTED"
    ERROR = "ERROR"
    HUMAN_ANSWERED = "HUMAN_ANSWERED"
    SIT_TONE_DETECTED = "SIT_TONE_DETECTED"
    SIT_TONE_BUSY = "SIT_TONE_BUSY"
    SIT_TONE_INVALID_NUMBER = "SIT_TONE_INVALID_NUMBER"
    FAX_MACHINE_DETECTED = "FAX_MACHINE_DETECTED"
    VOICEMAIL_BEEP = "VOICEMAIL_BEEP"
    VOICEMAIL_NO_BEEP = "VOICEMAIL_NO_BEEP"
    AMD_UNRESOLVED = "AMD_UNRESOLVED"
    AMD_UNANSWERED = "AMD_UNANSWERED"
    AMD_ERROR = "AMD_ERROR"
    AMD_NOT_APPLICABLE = "AMD_NOT_APPLICABLE"

    __str__ = str.__str__


AnsweringMachineDetectionStatusOrStr: TypeAlias = Annotated[
    AnsweringMachineDetectionStatus | str, open_enum_validator(AnsweringMachineDetectionStatus)
]
