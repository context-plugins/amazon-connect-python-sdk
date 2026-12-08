from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesAccessDeniedExceptionError(SdkBaseModel):
    message: str


class CasesAccessDeniedExceptionErrorDict(TypedDict):
    message: str
