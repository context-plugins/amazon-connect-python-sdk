from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CasesThrottlingException(SdkBaseModel):
    message: str


class CasesThrottlingExceptionDict(TypedDict):
    message: str
