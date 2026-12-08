from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.allowed_user_action import AllowedUserActionOrStr
from .post_accept_timeout_config import PostAcceptTimeoutConfig, PostAcceptTimeoutConfigDict


class Preview(SdkBaseModel):
    post_accept_timeout_config: PostAcceptTimeoutConfig = Field(alias="PostAcceptTimeoutConfig")
    allowed_user_actions: list[AllowedUserActionOrStr] = Field(alias="AllowedUserActions")
    """The actions the agent can perform after accepting the preview outbound contact."""


class PreviewDict(TypedDict):
    post_accept_timeout_config: PostAcceptTimeoutConfigDict
    allowed_user_actions: list[AllowedUserActionOrStr]
