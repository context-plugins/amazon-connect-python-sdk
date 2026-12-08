from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .problem_detail import ProblemDetail, ProblemDetailDict


class InvalidContactFlowExceptionError(SdkBaseModel):
    problems: Optional[list[ProblemDetail]] = UNSET
    """The problems with the flow. Please fix before trying again."""


class InvalidContactFlowExceptionErrorDict(TypedDict):
    problems: NotRequired[list[ProblemDetailDict]]
