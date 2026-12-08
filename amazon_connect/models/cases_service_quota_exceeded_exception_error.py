from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str


class CasesServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
