from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateWatchlistErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateWatchlistError:
    def map(self, status_code: int, content: bytes) -> CreateWatchlistErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_watchlist_error_mapper: Final[ErrorMapper[CreateWatchlistErrorBody]] = _CreateWatchlistError()
