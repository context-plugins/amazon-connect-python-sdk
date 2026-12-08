from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CaseIdentifierUnion(SdkBaseModel):
    """Exactly one member is set."""

    case_id: Optional[str] = Field(default=UNSET, alias="caseId")
    """The unique identifier of the case."""

    reference_id: Optional[str] = Field(default=UNSET, alias="referenceId")
    """The reference ID of the case. Reference IDs are unique within a domain, and uniqueness isn't case sensitive."""


class CaseIdentifierUnionDict(TypedDict):
    case_id: NotRequired[str]
    reference_id: NotRequired[str]
