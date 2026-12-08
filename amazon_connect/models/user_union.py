from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserUnion(SdkBaseModel):
    """Exactly one member is set."""

    user_arn: Optional[str] = Field(default=UNSET, alias="userArn")
    """Represents the Connect Customer ARN of the user."""

    custom_entity: Optional[str] = Field(default=UNSET, alias="customEntity")
    """Any provided entity."""


class UserUnionDict(TypedDict):
    user_arn: NotRequired[str]
    custom_entity: NotRequired[str]
