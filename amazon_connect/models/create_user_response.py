from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateUserResponse(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The identifier of the user account."""

    user_arn: Optional[str] = Field(default=UNSET, alias="UserArn")
    """The Amazon Resource Name (ARN) of the user account."""


class CreateUserResponseDict(TypedDict):
    user_id: NotRequired[str]
    user_arn: NotRequired[str]
