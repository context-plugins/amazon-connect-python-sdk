from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_flow_module import TypeFlowModuleOrStr


class FlowModule(SdkBaseModel):
    type_: Optional[TypeFlowModuleOrStr] = Field(default=UNSET, alias="Type")
    """Only Type we support is MCP."""

    flow_module_id: Optional[str] = Field(default=UNSET, alias="FlowModuleId")
    """If of Flow Modules invocable as tool"""


class FlowModuleDict(TypedDict):
    type_: NotRequired[TypeFlowModuleOrStr]
    flow_module_id: NotRequired[str]
