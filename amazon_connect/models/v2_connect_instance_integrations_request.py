from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .integration_config import IntegrationConfig, IntegrationConfigDict


class V2ConnectInstanceIntegrationsRequest(SdkBaseModel):
    integration_config: IntegrationConfig = Field(alias="integrationConfig")
    """Exactly one member is set."""


class V2ConnectInstanceIntegrationsRequestDict(TypedDict):
    integration_config: IntegrationConfigDict
