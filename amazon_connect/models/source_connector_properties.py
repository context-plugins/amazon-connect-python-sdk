from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .marketo_source_properties import MarketoSourceProperties, MarketoSourcePropertiesDict
from .s3_source_properties import S3SourceProperties, S3SourcePropertiesDict
from .salesforce_source_properties import SalesforceSourceProperties, SalesforceSourcePropertiesDict
from .service_now_source_properties import ServiceNowSourceProperties, ServiceNowSourcePropertiesDict
from .zendesk_source_properties import ZendeskSourceProperties, ZendeskSourcePropertiesDict


class SourceConnectorProperties(SdkBaseModel):
    marketo: Optional[MarketoSourceProperties] = Field(default=UNSET, alias="Marketo")
    s3: Optional[S3SourceProperties] = Field(default=UNSET, alias="S3")
    salesforce: Optional[SalesforceSourceProperties] = Field(default=UNSET, alias="Salesforce")
    service_now: Optional[ServiceNowSourceProperties] = Field(default=UNSET, alias="ServiceNow")
    zendesk: Optional[ZendeskSourceProperties] = Field(default=UNSET, alias="Zendesk")


class SourceConnectorPropertiesDict(TypedDict):
    marketo: NotRequired[MarketoSourcePropertiesDict]
    s3: NotRequired[S3SourcePropertiesDict]
    salesforce: NotRequired[SalesforceSourcePropertiesDict]
    service_now: NotRequired[ServiceNowSourcePropertiesDict]
    zendesk: NotRequired[ZendeskSourcePropertiesDict]
