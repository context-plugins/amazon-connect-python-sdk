from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsProfilesKeysRequest(SdkBaseModel):
    profile_id: str = Field(alias="ProfileId")
    """The unique identifier of a customer profile."""

    key_name: str = Field(alias="KeyName")
    """A searchable identifier of a customer profile. The predefined keys you can use include: _account, _profileId,
    _assetId, _caseId, _orderId, _fullName, _phone, _email, _ctrContactId, _marketoLeadId, _salesforceAccountId,
    _salesforceContactId, _salesforceAssetId, _zendeskUserId, _zendeskExternalId, _zendeskTicketId, _serviceNowSystemId,
    _serviceNowIncidentId, _segmentUserId, _shopifyCustomerId, _shopifyOrderId."""

    values: list[str] = Field(alias="Values")
    """A list of key values."""


class DomainsProfilesKeysRequestDict(TypedDict):
    profile_id: str
    key_name: str
    values: list[str]
