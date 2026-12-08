from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateCaseResponse(SdkBaseModel):
    case_id: str = Field(alias="caseId")
    """A unique identifier of the case."""

    case_arn: str = Field(alias="caseArn")
    """The Amazon Resource Name (ARN) of the case."""


class CreateCaseResponseDict(TypedDict):
    case_id: str
    case_arn: str
