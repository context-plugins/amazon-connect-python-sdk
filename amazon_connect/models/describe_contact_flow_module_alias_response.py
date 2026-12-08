from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_module_alias_info import ContactFlowModuleAliasInfo, ContactFlowModuleAliasInfoDict


class DescribeContactFlowModuleAliasResponse(SdkBaseModel):
    contact_flow_module_alias: Optional[ContactFlowModuleAliasInfo] = Field(
        default=UNSET, alias="ContactFlowModuleAlias"
    )


class DescribeContactFlowModuleAliasResponseDict(TypedDict):
    contact_flow_module_alias: NotRequired[ContactFlowModuleAliasInfoDict]
