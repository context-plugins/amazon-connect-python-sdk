from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .evaluation_review_notification_recipient import (
    EvaluationReviewNotificationRecipient,
    EvaluationReviewNotificationRecipientDict,
)


class EvaluationReviewConfiguration(SdkBaseModel):
    review_notification_recipients: list[EvaluationReviewNotificationRecipient] = Field(
        alias="ReviewNotificationRecipients"
    )
    """List of recipients who should be notified when a review is requested."""

    eligibility_days: Optional[int] = Field(default=UNSET, alias="EligibilityDays")
    """Number of days during which a request for review can be submitted for evaluations created from this form."""


class EvaluationReviewConfigurationDict(TypedDict):
    review_notification_recipients: list[EvaluationReviewNotificationRecipientDict]
    eligibility_days: NotRequired[int]
