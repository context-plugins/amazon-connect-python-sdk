from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartFraudsterRegistrationJobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartFraudsterRegistrationJobError:
    def map(self, status_code: int, content: bytes) -> StartFraudsterRegistrationJobErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_fraudster_registration_job_error_mapper: Final[
    ErrorMapper[StartFraudsterRegistrationJobErrorBody]
] = _StartFraudsterRegistrationJobError()
