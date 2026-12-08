from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMergeCasesStatusResponse(SdkBaseModel):
    status: str
    """The merge status of the case."""

    primary_case_id: Optional[str] = Field(default=UNSET, alias="primaryCaseId")
    """The unique identifier of the primary case of the merge."""

    secondary_case_ids: Optional[list[str]] = Field(default=UNSET, alias="secondaryCaseIds")
    """The unique identifiers of the secondary cases of the merge."""


class GetMergeCasesStatusResponseDict(TypedDict):
    status: str
    primary_case_id: NotRequired[str]
    secondary_case_ids: NotRequired[list[str]]
