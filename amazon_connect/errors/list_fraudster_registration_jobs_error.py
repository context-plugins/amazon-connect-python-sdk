from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListFraudsterRegistrationJobsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListFraudsterRegistrationJobsError:
    def map(self, status_code: int, content: bytes) -> ListFraudsterRegistrationJobsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_fraudster_registration_jobs_error_mapper: Final[
    ErrorMapper[ListFraudsterRegistrationJobsErrorBody]
] = _ListFraudsterRegistrationJobsError()
