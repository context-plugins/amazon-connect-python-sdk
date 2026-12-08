from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateIntegrationAssociationResponse(SdkBaseModel):
    integration_association_id: Optional[str] = Field(default=UNSET, alias="IntegrationAssociationId")
    """The identifier for the integration association."""

    integration_association_arn: Optional[str] = Field(default=UNSET, alias="IntegrationAssociationArn")
    """The Amazon Resource Name (ARN) for the association."""


class CreateIntegrationAssociationResponseDict(TypedDict):
    integration_association_id: NotRequired[str]
    integration_association_arn: NotRequired[str]
