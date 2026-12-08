from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_address_info import EmailAddressInfo, EmailAddressInfoDict
from .enums.traffic_type_amazon_connect_service_operations_api import TrafficTypeAmazonConnectServiceOperationsApiOrStr
from .outbound_additional_recipients import OutboundAdditionalRecipients, OutboundAdditionalRecipientsDict
from .outbound_email_content import OutboundEmailContent, OutboundEmailContentDict
from .source_campaign import SourceCampaign, SourceCampaignDict


class InstanceOutboundEmailRequest(SdkBaseModel):
    from_email_address: EmailAddressInfo = Field(alias="FromEmailAddress")
    destination_email_address: EmailAddressInfo = Field(alias="DestinationEmailAddress")
    additional_recipients: Optional[OutboundAdditionalRecipients] = Field(default=UNSET, alias="AdditionalRecipients")
    email_message: OutboundEmailContent = Field(alias="EmailMessage")
    traffic_type: TrafficTypeAmazonConnectServiceOperationsApiOrStr = Field(alias="TrafficType")
    """Denotes the class of traffic. Only the CAMPAIGN traffic type is supported."""

    source_campaign: Optional[SourceCampaign] = Field(default=UNSET, alias="SourceCampaign")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""


class InstanceOutboundEmailRequestDict(TypedDict):
    from_email_address: EmailAddressInfoDict
    destination_email_address: EmailAddressInfoDict
    additional_recipients: NotRequired[OutboundAdditionalRecipientsDict]
    email_message: OutboundEmailContentDict
    traffic_type: TrafficTypeAmazonConnectServiceOperationsApiOrStr
    source_campaign: NotRequired[SourceCampaignDict]
    client_token: NotRequired[str]
