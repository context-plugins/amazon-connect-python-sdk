from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AuthenticationProfileSummary(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier of the authentication profile."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the authentication profile summary."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the authentication profile summary."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Shows whether the authentication profile is the default authentication profile for the Connect Customer instance.
    The default authentication profile applies to all agents in an Connect Customer instance, unless overridden by
    another authentication profile."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The timestamp when the authentication profile summary was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region when the authentication profile summary was last modified."""


class AuthenticationProfileSummaryDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    is_default: NotRequired[bool]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
