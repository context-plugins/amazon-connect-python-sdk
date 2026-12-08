from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .problem_detail import ProblemDetail, ProblemDetailDict


class InvalidContactFlowModuleExceptionError(SdkBaseModel):
    problems: Optional[list[ProblemDetail]] = Field(default=UNSET, alias="Problems")


class InvalidContactFlowModuleExceptionErrorDict(TypedDict):
    problems: NotRequired[list[ProblemDetailDict]]
