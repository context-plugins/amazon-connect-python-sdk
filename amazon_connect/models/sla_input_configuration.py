from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cases_field_value_union import CasesFieldValueUnion, CasesFieldValueUnionDict


class SlaInputConfiguration(SdkBaseModel):
    name: str
    """Name of an SLA."""

    type_: str = Field(alias="type")
    """Type of SLA."""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """Unique identifier of a field."""

    target_field_values: Optional[list[CasesFieldValueUnion]] = Field(default=UNSET, alias="targetFieldValues")
    """Represents a list of target field values for the fieldId specified in SlaInputConfiguration. The SLA is
    considered met if any one of these target field values matches the actual field value."""

    target_sla_minutes: int = Field(alias="targetSlaMinutes")
    """Target duration in minutes within which an SLA should be completed."""


class SlaInputConfigurationDict(TypedDict):
    name: str
    type_: str
    field_id: NotRequired[str]
    target_field_values: NotRequired[list[CasesFieldValueUnionDict]]
    target_sla_minutes: int
