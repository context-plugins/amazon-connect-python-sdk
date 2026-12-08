from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .audit_event_field import AuditEventField, AuditEventFieldDict
from .audit_event_performed_by import AuditEventPerformedBy, AuditEventPerformedByDict
from .audit_merge_metadata import AuditMergeMetadata, AuditMergeMetadataDict


class AuditEvent(SdkBaseModel):
    event_id: str = Field(alias="eventId")
    """Unique identifier of a case audit history event."""

    type_: str = Field(alias="type")
    """The type of audit history event. Valid Values: Case.Created | Case.Updated | RelatedItem.Created |
    RelatedItem.Updated | RelatedItem.Deleted | Case.Merged Case.Merged summarizes a merge on each of the two cases that
    took part in it."""

    related_item_type: Optional[str] = Field(default=UNSET, alias="relatedItemType")
    """The Type of the related item."""

    performed_time: RFC3339DateTime = Field(alias="performedTime")
    """Time at which an Audit History event took place."""

    fields: list[AuditEventField]
    """A list of Case Audit History event fields."""

    performed_by: Optional[AuditEventPerformedBy] = Field(default=UNSET, alias="performedBy")
    merge_metadata: Optional[AuditMergeMetadata] = Field(default=UNSET, alias="mergeMetadata")


class AuditEventDict(TypedDict):
    event_id: str
    type_: str
    related_item_type: NotRequired[str]
    performed_time: RFC3339DateTime
    fields: list[AuditEventFieldDict]
    performed_by: NotRequired[AuditEventPerformedByDict]
    merge_metadata: NotRequired[AuditMergeMetadataDict]
