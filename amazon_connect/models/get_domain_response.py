from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetDomainResponse(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The unique identifier of the Cases domain."""

    domain_arn: str = Field(alias="domainArn")
    """The Amazon Resource Name (ARN) for the Cases domain."""

    name: str
    """The name of the Cases domain."""

    created_time: RFC3339DateTime = Field(alias="createdTime")
    """The timestamp when the Cases domain was created."""

    domain_status: str = Field(alias="domainStatus")
    """The status of the Cases domain."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that represent tags on a resource. Tags are used to organize, track, or control access
    for this resource."""


class GetDomainResponseDict(TypedDict):
    domain_id: str
    domain_arn: str
    name: str
    created_time: RFC3339DateTime
    domain_status: str
    tags: NotRequired[dict[str, str]]
