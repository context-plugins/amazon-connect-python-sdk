from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactFlowModuleAliasResponse(SdkBaseModel):
    contact_flow_module_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowModuleArn")
    """The Amazon Resource Name (ARN) of the flow module."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the alias."""


class CreateContactFlowModuleAliasResponseDict(TypedDict):
    contact_flow_module_arn: NotRequired[str]
    id: NotRequired[str]
