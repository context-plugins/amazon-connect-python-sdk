from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_profiles_integration_summary import (
    CustomerProfilesIntegrationSummary,
    CustomerProfilesIntegrationSummaryDict,
)
from .lambda_integration_summary import LambdaIntegrationSummary, LambdaIntegrationSummaryDict
from .q_connect_integration_summary import QConnectIntegrationSummary, QConnectIntegrationSummaryDict


class IntegrationSummary(SdkBaseModel):
    """Exactly one member is set."""

    customer_profiles: Optional[CustomerProfilesIntegrationSummary] = Field(default=UNSET, alias="customerProfiles")
    q_connect: Optional[QConnectIntegrationSummary] = Field(default=UNSET, alias="qConnect")
    lambda_: Optional[LambdaIntegrationSummary] = Field(default=UNSET, alias="lambda")


class IntegrationSummaryDict(TypedDict):
    customer_profiles: NotRequired[CustomerProfilesIntegrationSummaryDict]
    q_connect: NotRequired[QConnectIntegrationSummaryDict]
    lambda_: NotRequired[LambdaIntegrationSummaryDict]
