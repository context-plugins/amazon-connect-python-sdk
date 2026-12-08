from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSpeakerEnrollmentJobsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSpeakerEnrollmentJobsError:
    def map(self, status_code: int, content: bytes) -> ListSpeakerEnrollmentJobsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_speaker_enrollment_jobs_error_mapper: Final[
    ErrorMapper[ListSpeakerEnrollmentJobsErrorBody]
] = _ListSpeakerEnrollmentJobsError()
