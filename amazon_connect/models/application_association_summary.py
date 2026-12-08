from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplicationAssociationSummary(SdkBaseModel):
    application_association_arn: Optional[str] = Field(default=UNSET, alias="ApplicationAssociationArn")
    """The Amazon Resource Name (ARN) of the Application Association."""

    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The Amazon Resource Name (ARN) of the Application."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The identifier for the client that is associated with the Application Association."""


class ApplicationAssociationSummaryDict(TypedDict):
    application_association_arn: NotRequired[str]
    application_arn: NotRequired[str]
    client_id: NotRequired[str]
