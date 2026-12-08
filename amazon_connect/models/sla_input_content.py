from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sla_input_configuration import SlaInputConfiguration, SlaInputConfigurationDict


class SlaInputContent(SdkBaseModel):
    """Exactly one member is set."""

    sla_input_configuration: Optional[SlaInputConfiguration] = Field(default=UNSET, alias="slaInputConfiguration")


class SlaInputContentDict(TypedDict):
    sla_input_configuration: NotRequired[SlaInputConfigurationDict]
