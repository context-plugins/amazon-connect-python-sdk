from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .flow_module import FlowModule, FlowModuleDict


class ListSecurityProfileFlowModulesResponse(SdkBaseModel):
    allowed_flow_modules: Optional[list[FlowModule]] = Field(default=UNSET, alias="AllowedFlowModules")
    """A list of Flow Modules an AI Agent can invoke as a tool."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results. Use the value returned in the previous response in the next request to
    retrieve the next set of results."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time the flow module was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Region that flow module was last modified in."""


class ListSecurityProfileFlowModulesResponseDict(TypedDict):
    allowed_flow_modules: NotRequired[list[FlowModuleDict]]
    next_token: NotRequired[str]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
