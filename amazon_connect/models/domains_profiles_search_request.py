from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_search_key import AdditionalSearchKey, AdditionalSearchKeyDict
from .enums.logical_operator_amazon_connect_service_profiles_api import (
    LogicalOperatorAmazonConnectServiceProfilesApiOrStr,
)


class DomainsProfilesSearchRequest(SdkBaseModel):
    key_name: str = Field(alias="KeyName")
    """A searchable identifier of a customer profile. The predefined keys you can use to search include: _account,
    _profileId, _assetId, _caseId, _orderId, _fullName, _phone, _email, _ctrContactId, _marketoLeadId,
    _salesforceAccountId, _salesforceContactId, _salesforceAssetId, _zendeskUserId, _zendeskExternalId,
    _zendeskTicketId, _serviceNowSystemId, _serviceNowIncidentId, _segmentUserId, _shopifyCustomerId,
    _shopifyOrderId."""

    values: list[str] = Field(alias="Values")
    """A list of key values."""

    additional_search_keys: Optional[list[AdditionalSearchKey]] = Field(default=UNSET, alias="AdditionalSearchKeys")
    """A list of AdditionalSearchKey objects that are each searchable identifiers of a profile. Each AdditionalSearchKey
    object contains a KeyName and a list of Values associated with that specific key (i.e., a key-value(s) pair). These
    additional search keys will be used in conjunction with the LogicalOperator and the required KeyName and Values
    parameters to search for profiles that satisfy the search criteria."""

    logical_operator: Optional[LogicalOperatorAmazonConnectServiceProfilesApiOrStr] = Field(
        default=UNSET, alias="LogicalOperator"
    )
    """Relationship between all specified search keys that will be used to search for profiles. This includes the
    required KeyName and Values parameters as well as any key-value(s) pairs specified in the AdditionalSearchKeys list.
    This parameter influences which profiles will be returned in the response in the following manner: AND - The
    response only includes profiles that match all of the search keys. OR - The response includes profiles that match at
    least one of the search keys. The OR relationship is the default behavior if this parameter is not included in the
    request."""


class DomainsProfilesSearchRequestDict(TypedDict):
    key_name: str
    values: list[str]
    additional_search_keys: NotRequired[list[AdditionalSearchKeyDict]]
    logical_operator: NotRequired[LogicalOperatorAmazonConnectServiceProfilesApiOrStr]
