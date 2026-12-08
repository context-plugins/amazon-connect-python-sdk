from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatedByInfo(SdkBaseModel):
    """Exactly one member is set."""

    connect_user_arn: Optional[str] = Field(default=UNSET, alias="ConnectUserArn")
    """An agent ARN representing a connect user."""

    aws_identity_arn: Optional[str] = Field(default=UNSET, alias="AWSIdentityArn")
    """STS or IAM ARN representing the identity of API Caller. SDK users cannot populate this and this value is
    calculated automatically if ConnectUserArn is not provided."""


class CreatedByInfoDict(TypedDict):
    connect_user_arn: NotRequired[str]
    aws_identity_arn: NotRequired[str]
