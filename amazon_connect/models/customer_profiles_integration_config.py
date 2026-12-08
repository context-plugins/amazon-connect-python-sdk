from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomerProfilesIntegrationConfig(SdkBaseModel):
    domain_arn: str = Field(alias="domainArn")
    object_type_names: dict[str, str] = Field(alias="objectTypeNames")


class CustomerProfilesIntegrationConfigDict(TypedDict):
    domain_arn: str
    object_type_names: dict[str, str]
