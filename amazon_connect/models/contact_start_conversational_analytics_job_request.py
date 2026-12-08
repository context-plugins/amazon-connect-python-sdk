from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analytics_configuration import AnalyticsConfiguration, AnalyticsConfigurationDict
from .enums.analytics_mode_contact_start_conversational_analytics_job_request import (
    AnalyticsModeContactStartConversationalAnalyticsJobRequestOrStr,
)


class ContactStartConversationalAnalyticsJobRequest(SdkBaseModel):
    analytics_modes: list[AnalyticsModeContactStartConversationalAnalyticsJobRequestOrStr] = Field(
        alias="AnalyticsModes"
    )
    """The analytics modes to run for the contact. Valid values: PostContact."""

    analytics_configuration: AnalyticsConfiguration = Field(alias="AnalyticsConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class ContactStartConversationalAnalyticsJobRequestDict(TypedDict):
    analytics_modes: list[AnalyticsModeContactStartConversationalAnalyticsJobRequestOrStr]
    analytics_configuration: AnalyticsConfigurationDict
    client_token: NotRequired[str]
