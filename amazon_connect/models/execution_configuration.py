from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_integrations_schedule_configuration import (
    AppIntegrationsScheduleConfiguration,
    AppIntegrationsScheduleConfigurationDict,
)
from .enums.execution_mode import ExecutionModeOrStr
from .on_demand_configuration import OnDemandConfiguration, OnDemandConfigurationDict


class ExecutionConfiguration(SdkBaseModel):
    execution_mode: ExecutionModeOrStr = Field(alias="ExecutionMode")
    """The mode for data import/export execution."""

    on_demand_configuration: Optional[OnDemandConfiguration] = Field(default=UNSET, alias="OnDemandConfiguration")
    schedule_configuration: Optional[AppIntegrationsScheduleConfiguration] = Field(
        default=UNSET, alias="ScheduleConfiguration"
    )


class ExecutionConfigurationDict(TypedDict):
    execution_mode: ExecutionModeOrStr
    on_demand_configuration: NotRequired[OnDemandConfigurationDict]
    schedule_configuration: NotRequired[AppIntegrationsScheduleConfigurationDict]
