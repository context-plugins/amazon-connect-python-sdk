from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WhatsAppChannelSubtypeParameters(SdkBaseModel):
    destination_phone_number: str = Field(alias="destinationPhoneNumber")
    connect_source_phone_number_arn: Optional[str] = Field(default=UNSET, alias="connectSourcePhoneNumberArn")
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    template_parameters: dict[str, str] = Field(alias="templateParameters")


class WhatsAppChannelSubtypeParametersDict(TypedDict):
    destination_phone_number: str
    connect_source_phone_number_arn: NotRequired[str]
    template_arn: NotRequired[str]
    template_parameters: dict[str, str]
