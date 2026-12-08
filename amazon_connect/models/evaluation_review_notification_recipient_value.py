from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationReviewNotificationRecipientValue(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The user identifier for the notification recipient."""


class EvaluationReviewNotificationRecipientValueDict(TypedDict):
    user_id: NotRequired[str]
