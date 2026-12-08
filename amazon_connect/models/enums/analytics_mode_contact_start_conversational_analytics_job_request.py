from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalyticsModeContactStartConversationalAnalyticsJobRequest(str, Enum):
    POST_CONTACT = "PostContact"
    REAL_TIME = "RealTime"
    CONTACT_LENS = "ContactLens"
    AUTOMATED_INTERACTION = "AutomatedInteraction"

    __str__ = str.__str__


AnalyticsModeContactStartConversationalAnalyticsJobRequestOrStr: TypeAlias = Annotated[
    AnalyticsModeContactStartConversationalAnalyticsJobRequest | str,
    open_enum_validator(AnalyticsModeContactStartConversationalAnalyticsJobRequest),
]
