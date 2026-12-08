from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_flow_attribute_and_condition import ContactFlowAttributeAndCondition, ContactFlowAttributeAndConditionDict
from .contact_flow_type_condition import ContactFlowTypeCondition, ContactFlowTypeConditionDict
from .tag_condition import TagCondition, TagConditionDict


class ContactFlowAttributeFilter(SdkBaseModel):
    or_conditions: Optional[list[ContactFlowAttributeAndCondition]] = Field(default=UNSET, alias="OrConditions")
    """A list of conditions which would be applied together with an OR condition."""

    and_condition: Optional[ContactFlowAttributeAndCondition] = Field(default=UNSET, alias="AndCondition")
    tag_condition: Optional[TagCondition] = Field(default=UNSET, alias="TagCondition")
    contact_flow_type_condition: Optional[ContactFlowTypeCondition] = Field(
        default=UNSET, alias="ContactFlowTypeCondition"
    )


class ContactFlowAttributeFilterDict(TypedDict):
    or_conditions: NotRequired[list[ContactFlowAttributeAndConditionDict]]
    and_condition: NotRequired[ContactFlowAttributeAndConditionDict]
    tag_condition: NotRequired[TagConditionDict]
    contact_flow_type_condition: NotRequired[ContactFlowTypeConditionDict]
