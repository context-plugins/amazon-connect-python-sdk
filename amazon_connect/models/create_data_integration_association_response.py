from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDataIntegrationAssociationResponse(SdkBaseModel):
    data_integration_association_id: Optional[str] = Field(default=UNSET, alias="DataIntegrationAssociationId")
    """A unique identifier. for the DataIntegrationAssociation."""

    data_integration_arn: Optional[str] = Field(default=UNSET, alias="DataIntegrationArn")
    """The Amazon Resource Name (ARN) for the DataIntegration."""


class CreateDataIntegrationAssociationResponseDict(TypedDict):
    data_integration_association_id: NotRequired[str]
    data_integration_arn: NotRequired[str]
