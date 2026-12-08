from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AuditMergeMetadata(SdkBaseModel):
    merge_event_id: str = Field(alias="mergeEventId")
    """The unique identifier of the merge. All audit events produced by the same merge, on both cases, have the same
    value. Use it to group the changes that a merge made."""

    primary_case_id: str = Field(alias="primaryCaseId")
    """The unique identifier of the primary case of the merge."""

    secondary_case_id: str = Field(alias="secondaryCaseId")
    """The unique identifier of the secondary case of the merge."""


class AuditMergeMetadataDict(TypedDict):
    merge_event_id: str
    primary_case_id: str
    secondary_case_id: str
