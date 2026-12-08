from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationRecipientType(SdkBaseModel):
    user_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="UserTags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }. Connect Customer users with the specified tags will be notified."""

    user_ids: Optional[list[str]] = Field(default=UNSET, alias="UserIds")
    """A list of user IDs. Supports variable injection of $.ContactLens.ContactEvaluation.Agent.AgentId for
    OnContactEvaluationSubmit event source."""


class NotificationRecipientTypeDict(TypedDict):
    user_tags: NotRequired[dict[str, str]]
    user_ids: NotRequired[list[str]]
