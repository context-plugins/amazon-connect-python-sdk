from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.publish_status import PublishStatusOrStr
from .pre_evaluation_filters import PreEvaluationFilters, PreEvaluationFiltersDict
from .rule_action import RuleAction, RuleActionDict
from .rule_trigger_event_source import RuleTriggerEventSource, RuleTriggerEventSourceDict


class RulesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique name for the rule."""

    trigger_event_source: RuleTriggerEventSource = Field(alias="TriggerEventSource")
    function: str = Field(alias="Function")
    """The conditions of the rule."""

    actions: list[RuleAction] = Field(alias="Actions")
    """A list of actions to be run when the rule is triggered."""

    publish_status: PublishStatusOrStr = Field(alias="PublishStatus")
    """The publish status of the rule."""

    pre_evaluation_filters: Optional[PreEvaluationFilters] = Field(default=UNSET, alias="PreEvaluationFilters")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""


class RulesRequestDict(TypedDict):
    name: str
    trigger_event_source: RuleTriggerEventSourceDict
    function: str
    actions: list[RuleActionDict]
    publish_status: PublishStatusOrStr
    pre_evaluation_filters: NotRequired[PreEvaluationFiltersDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
