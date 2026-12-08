from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.behavior_sentiment_configuration import BehaviorSentimentConfigurationOrStr


class SentimentConfiguration(SdkBaseModel):
    behavior: BehaviorSentimentConfigurationOrStr = Field(alias="Behavior")
    """Controls whether sentiment analysis is applied to the analytics output. Valid values: Enable | Disable."""


class SentimentConfigurationDict(TypedDict):
    behavior: BehaviorSentimentConfigurationOrStr
