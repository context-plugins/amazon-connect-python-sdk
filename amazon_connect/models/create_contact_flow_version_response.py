from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactFlowVersionResponse(SdkBaseModel):
    contact_flow_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowArn")
    """The Amazon Resource Name (ARN) of the flow."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The identifier of the flow version."""


class CreateContactFlowVersionResponseDict(TypedDict):
    contact_flow_arn: NotRequired[str]
    version: NotRequired[int]
