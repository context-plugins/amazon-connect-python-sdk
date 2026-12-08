from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_module import ContactFlowModule, ContactFlowModuleDict


class DescribeContactFlowModuleResponse(SdkBaseModel):
    contact_flow_module: Optional[ContactFlowModule] = Field(default=UNSET, alias="ContactFlowModule")


class DescribeContactFlowModuleResponseDict(TypedDict):
    contact_flow_module: NotRequired[ContactFlowModuleDict]
