from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_lens_channel_configuration import ContactLensChannelConfiguration, ContactLensChannelConfigurationDict
from .contact_lens_redaction_configuration import (
    ContactLensRedactionConfiguration,
    ContactLensRedactionConfigurationDict,
)
from .contact_lens_sentiment_configuration import (
    ContactLensSentimentConfiguration,
    ContactLensSentimentConfigurationDict,
)
from .contact_lens_summary_configuration import ContactLensSummaryConfiguration, ContactLensSummaryConfigurationDict


class ConversationalAnalyticsConfiguration(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specifies whether conversational analytics is enabled for the contact."""

    language_locale: Optional[str] = Field(default=UNSET, alias="LanguageLocale")
    """The language locale that conversational analytics uses to analyze the contact (for example, en-US)."""

    language_locales: Optional[list[str]] = Field(default=UNSET, alias="LanguageLocales")
    """The language locales that conversational analytics uses to analyze the contact (for example, en-US and es-ES)."""

    channel_configuration: Optional[ContactLensChannelConfiguration] = Field(
        default=UNSET, alias="ChannelConfiguration"
    )
    redaction_configuration: Optional[ContactLensRedactionConfiguration] = Field(
        default=UNSET, alias="RedactionConfiguration"
    )
    summary_configuration: Optional[ContactLensSummaryConfiguration] = Field(
        default=UNSET, alias="SummaryConfiguration"
    )
    sentiment_configuration: Optional[ContactLensSentimentConfiguration] = Field(
        default=UNSET, alias="SentimentConfiguration"
    )


class ConversationalAnalyticsConfigurationDict(TypedDict):
    enabled: NotRequired[bool]
    language_locale: NotRequired[str]
    language_locales: NotRequired[list[str]]
    channel_configuration: NotRequired[ContactLensChannelConfigurationDict]
    redaction_configuration: NotRequired[ContactLensRedactionConfigurationDict]
    summary_configuration: NotRequired[ContactLensSummaryConfigurationDict]
    sentiment_configuration: NotRequired[ContactLensSentimentConfigurationDict]
