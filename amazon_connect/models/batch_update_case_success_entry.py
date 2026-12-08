from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .case_identifier import CaseIdentifier, CaseIdentifierDict


class BatchUpdateCaseSuccessEntry(SdkBaseModel):
    case_identifier: CaseIdentifier = Field(alias="caseIdentifier")


class BatchUpdateCaseSuccessEntryDict(TypedDict):
    case_identifier: CaseIdentifierDict
