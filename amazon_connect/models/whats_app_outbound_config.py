from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WhatsAppOutboundConfig(SdkBaseModel):
    connect_source_phone_number_arn: str = Field(alias="connectSourcePhoneNumberArn")
    wisdom_template_arn: str = Field(alias="wisdomTemplateArn")


class WhatsAppOutboundConfigDict(TypedDict):
    connect_source_phone_number_arn: str
    wisdom_template_arn: str
