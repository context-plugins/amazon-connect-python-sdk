from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_alias_info import ContactFlowAliasInfo, ContactFlowAliasInfoDict


class DescribeContactFlowAliasResponse(SdkBaseModel):
    contact_flow_alias: Optional[ContactFlowAliasInfo] = Field(default=UNSET, alias="ContactFlowAlias")


class DescribeContactFlowAliasResponseDict(TypedDict):
    contact_flow_alias: NotRequired[ContactFlowAliasInfoDict]
