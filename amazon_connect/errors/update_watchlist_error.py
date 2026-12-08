from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateWatchlistErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateWatchlistError:
    def map(self, status_code: int, content: bytes) -> UpdateWatchlistErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_watchlist_error_mapper: Final[ErrorMapper[UpdateWatchlistErrorBody]] = _UpdateWatchlistError()
