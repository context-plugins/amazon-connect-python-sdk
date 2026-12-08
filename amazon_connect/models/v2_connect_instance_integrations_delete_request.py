from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .integration_identifier import IntegrationIdentifier, IntegrationIdentifierDict


class V2ConnectInstanceIntegrationsDeleteRequest(SdkBaseModel):
    integration_identifier: IntegrationIdentifier = Field(alias="integrationIdentifier")
    """Exactly one member is set."""


class V2ConnectInstanceIntegrationsDeleteRequestDict(TypedDict):
    integration_identifier: IntegrationIdentifierDict
