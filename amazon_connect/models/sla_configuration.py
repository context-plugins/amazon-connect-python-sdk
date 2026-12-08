from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cases_field_value_union import CasesFieldValueUnion, CasesFieldValueUnionDict


class SlaConfiguration(SdkBaseModel):
    name: str
    """Name of an SLA."""

    type_: str = Field(alias="type")
    """Type of SLA."""

    status: str
    """Status of an SLA."""

    field_id: Optional[str] = Field(default=UNSET, alias="fieldId")
    """Unique identifier of a field."""

    target_field_values: Optional[list[CasesFieldValueUnion]] = Field(default=UNSET, alias="targetFieldValues")
    """Represents a list of target field values for the fieldId specified in SlaConfiguration."""

    target_time: RFC3339DateTime = Field(alias="targetTime")
    """Target time by which an SLA should be completed."""

    completion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completionTime")
    """Time at which an SLA was completed."""


class SlaConfigurationDict(TypedDict):
    name: str
    type_: str
    status: str
    field_id: NotRequired[str]
    target_field_values: NotRequired[list[CasesFieldValueUnionDict]]
    target_time: RFC3339DateTime
    completion_time: NotRequired[RFC3339DateTime]
