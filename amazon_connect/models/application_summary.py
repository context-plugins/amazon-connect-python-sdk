from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.application_type import ApplicationTypeOrStr


class ApplicationSummary(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the Application."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A unique identifier for the Application."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the application."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the application."""

    created_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedTime")
    """The time when the application was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """The time when the application was last modified."""

    last_modified_region: Optional[str] = Field(default=UNSET, alias="LastModifiedRegion")
    """The Amazon Web Services Region where the application was last modified."""

    is_service: Optional[bool] = Field(default=UNSET, alias="IsService")
    """Indicates whether the application is a service."""

    application_type: Optional[ApplicationTypeOrStr] = Field(default=UNSET, alias="ApplicationType")
    """The type of application."""


class ApplicationSummaryDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    namespace: NotRequired[str]
    created_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_modified_region: NotRequired[str]
    is_service: NotRequired[bool]
    application_type: NotRequired[ApplicationTypeOrStr]
