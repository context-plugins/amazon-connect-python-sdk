from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .appflow_integration import AppflowIntegration, AppflowIntegrationDict


class ProfileIntegrationConfig(SdkBaseModel):
    appflow_integration: Optional[AppflowIntegration] = Field(default=UNSET, alias="AppflowIntegration")


class ProfileIntegrationConfigDict(TypedDict):
    appflow_integration: NotRequired[AppflowIntegrationDict]
