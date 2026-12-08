from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_type_condition import ContactFlowTypeCondition, ContactFlowTypeConditionDict
from .tag_condition import TagCondition, TagConditionDict


class ContactFlowAttributeAndCondition(SdkBaseModel):
    tag_conditions: Optional[list[TagCondition]] = Field(default=UNSET, alias="TagConditions")
    """Tag-based conditions for contact flow filtering."""

    contact_flow_type_condition: Optional[ContactFlowTypeCondition] = Field(
        default=UNSET, alias="ContactFlowTypeCondition"
    )


class ContactFlowAttributeAndConditionDict(TypedDict):
    tag_conditions: NotRequired[list[TagConditionDict]]
    contact_flow_type_condition: NotRequired[ContactFlowTypeConditionDict]
