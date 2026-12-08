from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.contact_flow_type_amazon_connect_service_operations_api import (
    ContactFlowTypeAmazonConnectServiceOperationsApiOrStr,
)


class ContactFlowTypeCondition(SdkBaseModel):
    contact_flow_type: Optional[ContactFlowTypeAmazonConnectServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="ContactFlowType"
    )
    """Contact flow type of the contact flow type condition."""


class ContactFlowTypeConditionDict(TypedDict):
    contact_flow_type: NotRequired[ContactFlowTypeAmazonConnectServiceOperationsApiOrStr]
