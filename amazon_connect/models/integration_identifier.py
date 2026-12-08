from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_profiles_integration_identifier import (
    CustomerProfilesIntegrationIdentifier,
    CustomerProfilesIntegrationIdentifierDict,
)
from .lambda_integration_identifier import LambdaIntegrationIdentifier, LambdaIntegrationIdentifierDict
from .q_connect_integration_identifier import QConnectIntegrationIdentifier, QConnectIntegrationIdentifierDict


class IntegrationIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    customer_profiles: Optional[CustomerProfilesIntegrationIdentifier] = Field(default=UNSET, alias="customerProfiles")
    q_connect: Optional[QConnectIntegrationIdentifier] = Field(default=UNSET, alias="qConnect")
    lambda_: Optional[LambdaIntegrationIdentifier] = Field(default=UNSET, alias="lambda")


class IntegrationIdentifierDict(TypedDict):
    customer_profiles: NotRequired[CustomerProfilesIntegrationIdentifierDict]
    q_connect: NotRequired[QConnectIntegrationIdentifierDict]
    lambda_: NotRequired[LambdaIntegrationIdentifierDict]
