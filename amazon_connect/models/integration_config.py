from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_profiles_integration_config import (
    CustomerProfilesIntegrationConfig,
    CustomerProfilesIntegrationConfigDict,
)
from .lambda_integration_config import LambdaIntegrationConfig, LambdaIntegrationConfigDict
from .q_connect_integration_config import QConnectIntegrationConfig, QConnectIntegrationConfigDict


class IntegrationConfig(SdkBaseModel):
    """Exactly one member is set."""

    customer_profiles: Optional[CustomerProfilesIntegrationConfig] = Field(default=UNSET, alias="customerProfiles")
    q_connect: Optional[QConnectIntegrationConfig] = Field(default=UNSET, alias="qConnect")
    lambda_: Optional[LambdaIntegrationConfig] = Field(default=UNSET, alias="lambda")


class IntegrationConfigDict(TypedDict):
    customer_profiles: NotRequired[CustomerProfilesIntegrationConfigDict]
    q_connect: NotRequired[QConnectIntegrationConfigDict]
    lambda_: NotRequired[LambdaIntegrationConfigDict]
