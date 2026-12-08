from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .case_identifier import CaseIdentifier, CaseIdentifierDict


class BatchUpdateCaseErrorEntry(SdkBaseModel):
    case_identifier: CaseIdentifier = Field(alias="caseIdentifier")
    error_code: str = Field(alias="errorCode")
    """The error code. For possible values, see failedCases."""

    error_message: str = Field(alias="errorMessage")
    """A message that describes the error."""


class BatchUpdateCaseErrorEntryDict(TypedDict):
    case_identifier: CaseIdentifierDict
    error_code: str
    error_message: str
