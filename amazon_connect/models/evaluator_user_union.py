from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluatorUserUnion(SdkBaseModel):
    """Exactly one member is set."""

    connect_user_arn: Optional[str] = Field(default=UNSET, alias="ConnectUserArn")
    """Represents the Connect Customer ARN of the user."""


class EvaluatorUserUnionDict(TypedDict):
    connect_user_arn: NotRequired[str]
