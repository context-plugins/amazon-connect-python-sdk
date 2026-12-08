from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .evaluation_review_notification_recipient_value import (
    EvaluationReviewNotificationRecipientValue,
    EvaluationReviewNotificationRecipientValueDict,
)


class EvaluationReviewNotificationRecipient(SdkBaseModel):
    type_: Literal["USER_ID"] = Field(default="USER_ID", alias="Type")
    """The type of notification recipient."""

    value: EvaluationReviewNotificationRecipientValue = Field(alias="Value")


class EvaluationReviewNotificationRecipientDict(TypedDict):
    type_: Literal["USER_ID"]
    value: EvaluationReviewNotificationRecipientValueDict
