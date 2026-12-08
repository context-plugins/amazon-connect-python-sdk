from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sla_configuration import SlaConfiguration, SlaConfigurationDict


class SlaContent(SdkBaseModel):
    sla_configuration: SlaConfiguration = Field(alias="slaConfiguration")


class SlaContentDict(TypedDict):
    sla_configuration: SlaConfigurationDict
