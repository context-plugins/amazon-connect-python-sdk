from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EmailChannelSubtypeParameters(SdkBaseModel):
    destination_email_address: str = Field(alias="destinationEmailAddress")
    connect_source_email_address: Optional[str] = Field(default=UNSET, alias="connectSourceEmailAddress")
    template_arn: Optional[str] = Field(default=UNSET, alias="templateArn")
    template_parameters: dict[str, str] = Field(alias="templateParameters")


class EmailChannelSubtypeParametersDict(TypedDict):
    destination_email_address: str
    connect_source_email_address: NotRequired[str]
    template_arn: NotRequired[str]
    template_parameters: dict[str, str]
