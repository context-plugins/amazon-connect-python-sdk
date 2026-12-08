from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactFlowResponse(SdkBaseModel):
    contact_flow_id: Optional[str] = Field(default=UNSET, alias="ContactFlowId")
    """The identifier of the flow."""

    contact_flow_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowArn")
    """The Amazon Resource Name (ARN) of the flow."""

    flow_content_sha256: Optional[str] = Field(default=UNSET, alias="FlowContentSha256")
    """Indicates the checksum value of the latest published flow content."""


class CreateContactFlowResponseDict(TypedDict):
    contact_flow_id: NotRequired[str]
    contact_flow_arn: NotRequired[str]
    flow_content_sha256: NotRequired[str]
