from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesThrottlingExceptionError(SdkBaseModel):
    message: str


class CasesThrottlingExceptionErrorDict(TypedDict):
    message: str
