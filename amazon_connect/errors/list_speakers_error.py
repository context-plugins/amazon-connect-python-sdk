from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSpeakersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSpeakersError:
    def map(self, status_code: int, content: bytes) -> ListSpeakersErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_speakers_error_mapper: Final[ErrorMapper[ListSpeakersErrorBody]] = _ListSpeakersError()
