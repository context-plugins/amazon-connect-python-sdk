from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateContactFlowAliasResponse(SdkBaseModel):
    contact_flow_arn: Optional[str] = Field(default=UNSET, alias="ContactFlowArn")
    """The Amazon Resource Name (ARN) of the flow."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the alias."""


class CreateContactFlowAliasResponseDict(TypedDict):
    contact_flow_arn: NotRequired[str]
    id: NotRequired[str]
