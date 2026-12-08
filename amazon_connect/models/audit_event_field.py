from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_event_field_value_union import AuditEventFieldValueUnion, AuditEventFieldValueUnionDict


class AuditEventField(SdkBaseModel):
    event_field_id: str = Field(alias="eventFieldId")
    """Unique identifier of field in an Audit History entry."""

    old_value: Optional[AuditEventFieldValueUnion] = Field(default=UNSET, alias="oldValue")
    """Exactly one member is set."""

    new_value: AuditEventFieldValueUnion = Field(alias="newValue")
    """Exactly one member is set."""


class AuditEventFieldDict(TypedDict):
    event_field_id: str
    old_value: NotRequired[AuditEventFieldValueUnionDict]
    new_value: AuditEventFieldValueUnionDict
