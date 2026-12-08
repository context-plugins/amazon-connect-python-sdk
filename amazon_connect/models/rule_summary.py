from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_summary import ActionSummary, ActionSummaryDict
from .enums.event_source_name import EventSourceNameOrStr
from .enums.publish_status import PublishStatusOrStr
from .enums.rule_capability_tier import RuleCapabilityTierOrStr


class RuleSummary(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule."""

    rule_id: str = Field(alias="RuleId")
    """A unique identifier for the rule."""

    rule_arn: str = Field(alias="RuleArn")
    """The Amazon Resource Name (ARN) of the rule."""

    event_source_name: EventSourceNameOrStr = Field(alias="EventSourceName")
    """The name of the event source."""

    publish_status: PublishStatusOrStr = Field(alias="PublishStatus")
    """The publish status of the rule."""

    rule_capability_tiers: Optional[list[RuleCapabilityTierOrStr]] = Field(default=UNSET, alias="RuleCapabilityTiers")
    """The list of capability tiers associated with the rule. Used for categorizing rules by capability (for example,
    GenerativeAI)."""

    action_summaries: list[ActionSummary] = Field(alias="ActionSummaries")
    """A list of ActionTypes associated with a rule."""

    created_time: RFC3339DateTime = Field(alias="CreatedTime")
    """The timestamp for when the rule was created."""

    last_updated_time: RFC3339DateTime = Field(alias="LastUpdatedTime")
    """The timestamp for when the rule was last updated."""


class RuleSummaryDict(TypedDict):
    name: str
    rule_id: str
    rule_arn: str
    event_source_name: EventSourceNameOrStr
    publish_status: PublishStatusOrStr
    rule_capability_tiers: NotRequired[list[RuleCapabilityTierOrStr]]
    action_summaries: list[ActionSummaryDict]
    created_time: RFC3339DateTime
    last_updated_time: RFC3339DateTime
