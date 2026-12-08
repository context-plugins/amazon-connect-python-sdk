from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserQuickConnectConfig(SdkBaseModel):
    user_id: str = Field(alias="UserId")
    """The identifier of the user."""

    contact_flow_id: str = Field(alias="ContactFlowId")
    """The identifier of the flow."""


class UserQuickConnectConfigDict(TypedDict):
    user_id: str
    contact_flow_id: str
