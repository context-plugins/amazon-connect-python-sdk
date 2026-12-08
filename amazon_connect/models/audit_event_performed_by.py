from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_union import UserUnion, UserUnionDict


class AuditEventPerformedBy(SdkBaseModel):
    user: Optional[UserUnion] = UNSET
    """Exactly one member is set."""

    iam_principal_arn: str = Field(alias="iamPrincipalArn")
    """Unique identifier of an IAM role."""


class AuditEventPerformedByDict(TypedDict):
    user: NotRequired[UserUnionDict]
    iam_principal_arn: str
