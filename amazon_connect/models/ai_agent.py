from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_connect_service_operations_api import TypeAmazonConnectServiceOperationsApiOrStr


class AiAgent(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the AI agent."""

    type_: Optional[TypeAmazonConnectServiceOperationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of the AI agent. The valid value is THIRD_PARTY."""


class AiAgentDict(TypedDict):
    arn: NotRequired[str]
    type_: NotRequired[TypeAmazonConnectServiceOperationsApiOrStr]
