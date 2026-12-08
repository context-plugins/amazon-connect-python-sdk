from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .language_configuration import LanguageConfiguration, LanguageConfigurationDict
from .redaction_configuration import RedactionConfiguration, RedactionConfigurationDict
from .rules_configuration import RulesConfiguration, RulesConfigurationDict
from .sentiment_configuration import SentimentConfiguration, SentimentConfigurationDict
from .summary_configuration import SummaryConfiguration, SummaryConfigurationDict


class AnalyticsConfiguration(SdkBaseModel):
    language_configuration: LanguageConfiguration = Field(alias="LanguageConfiguration")
    redaction_configuration: RedactionConfiguration = Field(alias="RedactionConfiguration")
    sentiment_configuration: SentimentConfiguration = Field(alias="SentimentConfiguration")
    summary_configuration: SummaryConfiguration = Field(alias="SummaryConfiguration")
    rules_configuration: RulesConfiguration = Field(alias="RulesConfiguration")


class AnalyticsConfigurationDict(TypedDict):
    language_configuration: LanguageConfigurationDict
    redaction_configuration: RedactionConfigurationDict
    sentiment_configuration: SentimentConfigurationDict
    summary_configuration: SummaryConfigurationDict
    rules_configuration: RulesConfigurationDict
