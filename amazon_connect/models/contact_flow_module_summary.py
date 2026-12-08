from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_active import StateActiveOrStr


class ContactFlowModuleSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the flow module."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the flow module."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow module."""

    state: Optional[StateActiveOrStr] = Field(default=UNSET, alias="State")
    """The type of flow module."""


class ContactFlowModuleSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    state: NotRequired[StateActiveOrStr]
