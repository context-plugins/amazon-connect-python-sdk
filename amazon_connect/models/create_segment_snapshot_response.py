from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateSegmentSnapshotResponse(SdkBaseModel):
    snapshot_id: str = Field(alias="SnapshotId")
    """The unique identifier of the segment snapshot."""


class CreateSegmentSnapshotResponseDict(TypedDict):
    snapshot_id: str
