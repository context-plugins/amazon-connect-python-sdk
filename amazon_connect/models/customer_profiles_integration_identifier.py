from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomerProfilesIntegrationIdentifier(SdkBaseModel):
    domain_arn: str = Field(alias="domainArn")


class CustomerProfilesIntegrationIdentifierDict(TypedDict):
    domain_arn: str
