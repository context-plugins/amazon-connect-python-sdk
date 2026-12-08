from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesServiceQuotaExceededException(SdkBaseModel):
    message: str


class CasesServiceQuotaExceededExceptionDict(TypedDict):
    message: str
