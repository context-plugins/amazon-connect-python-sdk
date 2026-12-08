from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartSpeakerEnrollmentJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartSpeakerEnrollmentJobError:
    def map(self, status_code: int, content: bytes) -> StartSpeakerEnrollmentJobErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_speaker_enrollment_job_error_mapper: Final[
    ErrorMapper[StartSpeakerEnrollmentJobErrorBody]
] = _StartSpeakerEnrollmentJobError()
