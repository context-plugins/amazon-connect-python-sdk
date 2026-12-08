from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.publish_status import PublishStatusOrStr
from .enums.rule_capability_tier import RuleCapabilityTierOrStr
from .pre_evaluation_filters import PreEvaluationFilters, PreEvaluationFiltersDict
from .rule_action import RuleAction, RuleActionDict
from .rule_trigger_event_source import RuleTriggerEventSource, RuleTriggerEventSourceDict


class Rule(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule."""

    rule_id: str = Field(alias="RuleId")
    """A unique identifier for the rule."""

    rule_arn: str = Field(alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""

    trigger_event_source: RuleTriggerEventSource = Field(alias="TriggerEventSource")
    rule_capability_tiers: Optional[list[RuleCapabilityTierOrStr]] = Field(default=UNSET, alias="RuleCapabilityTiers")
    """The list of capability tiers associated with the rule. Used for categorizing rules by capability (for example,
    GenerativeAI)."""

    function: str = Field(alias="Function")
    """The conditions of the rule."""

    actions: list[RuleAction] = Field(alias="Actions")
    """A list of actions to be run when the rule is triggered."""

    publish_status: PublishStatusOrStr = Field(alias="PublishStatus")
    """The publish status of the rule."""

    pre_evaluation_filters: Optional[PreEvaluationFilters] = Field(default=UNSET, alias="PreEvaluationFilters")
    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the rule was created."""

    last_updated_time: RFC3339DateTime = Field(alias="LastUpdatedTime")
    """The timestamp for the when the rule was last updated."""

    last_updated_by: str = Field(alias="LastUpdatedBy")
    """The Amazon Resource Name (ARN) of the user who last updated the rule."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class RuleDict(TypedDict):
    name: str
    rule_id: str
    rule_arn: str
    trigger_event_source: RuleTriggerEventSourceDict
    rule_capability_tiers: NotRequired[list[RuleCapabilityTierOrStr]]
    function: str
    actions: list[RuleActionDict]
    publish_status: PublishStatusOrStr
    pre_evaluation_filters: NotRequired[PreEvaluationFiltersDict]
    created_time: RFC3339DateTime
    last_updated_time: RFC3339DateTime
    last_updated_by: str
    tags: NotRequired[dict[str, str]]
