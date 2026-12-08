from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_value_union import FieldValueUnion, FieldValueUnionDict


class CaseSlaConfiguration(SdkBaseModel):
    name: str = Field(alias="Name")
    """Name of an SLA."""

    type_: Literal["CaseField"] = Field(default="CaseField", alias="Type")
    """Type of SLA for Case SlaAssignmentType."""

    field_id: Optional[str] = Field(default=UNSET, alias="FieldId")
    """Unique identifier of a Case field."""

    target_field_values: Optional[list[FieldValueUnion]] = Field(default=UNSET, alias="TargetFieldValues")
    """Represents a list of target field values for the fieldId specified in CaseSlaConfiguration. The SLA is considered
    met if any one of these target field values matches the actual field value."""

    target_sla_minutes: int = Field(alias="TargetSlaMinutes")
    """Target duration in minutes within which an SLA should be completed."""


class CaseSlaConfigurationDict(TypedDict):
    name: str
    type_: Literal["CaseField"]
    field_id: NotRequired[str]
    target_field_values: NotRequired[list[FieldValueUnionDict]]
    target_sla_minutes: int
