from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .case_identifier_union import CaseIdentifierUnion, CaseIdentifierUnionDict


class BatchUpdateCaseIdentifier(SdkBaseModel):
    case_identifier: CaseIdentifierUnion = Field(alias="caseIdentifier")
    """Exactly one member is set."""


class BatchUpdateCaseIdentifierDict(TypedDict):
    case_identifier: CaseIdentifierUnionDict
