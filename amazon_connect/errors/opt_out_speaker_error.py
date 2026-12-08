from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OptOutSpeakerErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OptOutSpeakerError:
    def map(self, status_code: int, content: bytes) -> OptOutSpeakerErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opt_out_speaker_error_mapper: Final[ErrorMapper[OptOutSpeakerErrorBody]] = _OptOutSpeakerError()
