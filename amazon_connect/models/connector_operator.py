from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.marketo import MarketoOrStr
from .enums.s3 import S3OrStr
from .enums.salesforce import SalesforceOrStr
from .enums.service_now import ServiceNowOrStr
from .enums.zendesk import ZendeskOrStr


class ConnectorOperator(SdkBaseModel):
    marketo: Optional[MarketoOrStr] = Field(default=UNSET, alias="Marketo")
    """The operation to be performed on the provided Marketo source fields."""

    s3: Optional[S3OrStr] = Field(default=UNSET, alias="S3")
    """The operation to be performed on the provided Amazon S3 source fields."""

    salesforce: Optional[SalesforceOrStr] = Field(default=UNSET, alias="Salesforce")
    """The operation to be performed on the provided Salesforce source fields."""

    service_now: Optional[ServiceNowOrStr] = Field(default=UNSET, alias="ServiceNow")
    """The operation to be performed on the provided ServiceNow source fields."""

    zendesk: Optional[ZendeskOrStr] = Field(default=UNSET, alias="Zendesk")
    """The operation to be performed on the provided Zendesk source fields."""


class ConnectorOperatorDict(TypedDict):
    marketo: NotRequired[MarketoOrStr]
    s3: NotRequired[S3OrStr]
    salesforce: NotRequired[SalesforceOrStr]
    service_now: NotRequired[ServiceNowOrStr]
    zendesk: NotRequired[ZendeskOrStr]
