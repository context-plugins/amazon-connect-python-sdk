from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_type_domains_profiles_history_records_request import (
    ActionTypeDomainsProfilesHistoryRecordsRequestOrStr,
)


class DomainsProfilesHistoryRecordsRequest(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The identifier of the profile to be taken."""

    object_type_name: Optional[str] = Field(default=UNSET, alias="ObjectTypeName")
    """Applies a filter to include profile history records only with the specified ObjectTypeName value in the
    response."""

    action_type: Optional[ActionTypeDomainsProfilesHistoryRecordsRequestOrStr] = Field(
        default=UNSET, alias="ActionType"
    )
    """Applies a filter to include profile history records only with the specified ActionType value in the response."""

    performed_by: Optional[str] = Field(default=UNSET, alias="PerformedBy")
    """Applies a filter to include profile history records only with the specified PerformedBy value in the response.
    The PerformedBy value can be the Amazon Resource Name (ARN) of the person or service principal who performed the
    action."""


class DomainsProfilesHistoryRecordsRequestDict(TypedDict):
    profile_id: str
    object_type_name: NotRequired[str]
    action_type: NotRequired[ActionTypeDomainsProfilesHistoryRecordsRequestOrStr]
    performed_by: NotRequired[str]
