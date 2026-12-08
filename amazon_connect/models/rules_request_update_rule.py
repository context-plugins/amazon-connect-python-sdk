from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.publish_status import PublishStatusOrStr
from .pre_evaluation_filters import PreEvaluationFilters, PreEvaluationFiltersDict
from .rule_action import RuleAction, RuleActionDict


class RulesRequestUpdateRule(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule. You can change the name only if TriggerEventSource is one of the following values:
    OnZendeskTicketCreate | OnZendeskTicketStatusUpdate | OnSalesforceCaseCreate"""

    function: str = Field(alias="Function")
    """The conditions of the rule."""

    actions: list[RuleAction] = Field(alias="Actions")
    """A list of actions to be run when the rule is triggered."""

    publish_status: PublishStatusOrStr = Field(alias="PublishStatus")
    """The publish status of the rule."""

    pre_evaluation_filters: Optional[PreEvaluationFilters] = Field(default=UNSET, alias="PreEvaluationFilters")


class RulesRequestUpdateRuleDict(TypedDict):
    name: str
    function: str
    actions: list[RuleActionDict]
    publish_status: PublishStatusOrStr
    pre_evaluation_filters: NotRequired[PreEvaluationFiltersDict]
