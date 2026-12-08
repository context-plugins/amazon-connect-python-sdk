from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesConflictExceptionError(SdkBaseModel):
    message: str


class CasesConflictExceptionErrorDict(TypedDict):
    message: str
