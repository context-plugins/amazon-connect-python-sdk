from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailOutboundConfig(SdkBaseModel):
    connect_source_email_address: str = Field(alias="connectSourceEmailAddress")
    source_email_address_display_name: Optional[str] = Field(default=UNSET, alias="sourceEmailAddressDisplayName")
    wisdom_template_arn: str = Field(alias="wisdomTemplateArn")


class EmailOutboundConfigDict(TypedDict):
    connect_source_email_address: str
    source_email_address_display_name: NotRequired[str]
    wisdom_template_arn: str
