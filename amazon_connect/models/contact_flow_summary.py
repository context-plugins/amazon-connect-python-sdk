from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_flow_state import ContactFlowStateOrStr
from .enums.contact_flow_status import ContactFlowStatusOrStr
from .enums.contact_flow_type import ContactFlowTypeOrStr


class ContactFlowSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the flow."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the flow."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the flow."""

    contact_flow_type: Optional[ContactFlowTypeOrStr] = Field(default=UNSET, alias="ContactFlowType")
    """The type of flow."""

    contact_flow_state: Optional[ContactFlowStateOrStr] = Field(default=UNSET, alias="ContactFlowState")
    """The type of flow."""

    contact_flow_status: Optional[ContactFlowStatusOrStr] = Field(default=UNSET, alias="ContactFlowStatus")
    """The status of the flow."""


class ContactFlowSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    contact_flow_type: NotRequired[ContactFlowTypeOrStr]
    contact_flow_state: NotRequired[ContactFlowStateOrStr]
    contact_flow_status: NotRequired[ContactFlowStatusOrStr]
