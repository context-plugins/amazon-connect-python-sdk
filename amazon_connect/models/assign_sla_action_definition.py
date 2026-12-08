from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .case_sla_configuration import CaseSlaConfiguration, CaseSlaConfigurationDict


class AssignSlaActionDefinition(SdkBaseModel):
    sla_assignment_type: Literal["CASES"] = Field(default="CASES", alias="SlaAssignmentType")
    """Type of SLA assignment."""

    case_sla_configuration: Optional[CaseSlaConfiguration] = Field(default=UNSET, alias="CaseSlaConfiguration")


class AssignSlaActionDefinitionDict(TypedDict):
    sla_assignment_type: Literal["CASES"]
    case_sla_configuration: NotRequired[CaseSlaConfigurationDict]
