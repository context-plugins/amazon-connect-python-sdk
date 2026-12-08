from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProblemDetail(SdkBaseModel):
    message: Optional[str] = UNSET
    """The problem detail's message."""


class ProblemDetailDict(TypedDict):
    message: NotRequired[str]
