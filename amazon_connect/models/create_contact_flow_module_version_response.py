from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactFlowModuleVersionResponse(SdkBaseModel):
    contact_flow_module_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowModuleArn")
    """The Amazon Resource Name (ARN) of the flow module."""

    version: Optional[int] = Field(default=UNSET, alias="Version")
    """The version of the flow module."""


class CreateContactFlowModuleVersionResponseDict(TypedDict):
    contact_flow_module_arn: NotRequired[str]
    version: NotRequired[int]
