from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateDomainResponse(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Cases domain."""

    domain_arn: str = Field(alias="domainArn")
    """The Amazon Resource Name (ARN) for the Cases domain."""

    domain_status: str = Field(alias="domainStatus")
    """The status of the domain."""


class CreateDomainResponseDict(TypedDict):
    domain_id: str
    domain_arn: str
    domain_status: str
