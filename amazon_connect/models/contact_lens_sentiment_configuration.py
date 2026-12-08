from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactLensSentimentConfiguration(SdkBaseModel):
    behavior: Optional[str] = Field(default=UNSET, alias="Behavior")
    """Specifies whether sentiment analysis is enabled for the contact. The default value is Disable. Valid values:
    Enable – Sentiment analysis is performed on the contact. Disable – Sentiment analysis is not performed on the
    contact."""


class ContactLensSentimentConfigurationDict(TypedDict):
    behavior: NotRequired[str]
