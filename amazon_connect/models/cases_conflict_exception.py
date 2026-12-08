from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesConflictException(SdkBaseModel):
    message: str


class CasesConflictExceptionDict(TypedDict):
    message: str
