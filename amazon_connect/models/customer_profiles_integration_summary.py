from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomerProfilesIntegrationSummary(SdkBaseModel):
    domain_arn: str = Field(alias="domainArn")
    object_type_names: dict[str, str] = Field(alias="objectTypeNames")


class CustomerProfilesIntegrationSummaryDict(TypedDict):
    domain_arn: str
    object_type_names: dict[str, str]
