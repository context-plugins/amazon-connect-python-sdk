from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_contact import ResourceTypeContactOrStr


class ResourceInUseExceptionErrorAmazonConnectServiceOperationsApi(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    resource_type: Optional[ResourceTypeContactOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The identifier for the resource."""


class ResourceInUseExceptionErrorAmazonConnectServiceOperationsApiDict(TypedDict):
    message: NotRequired[str]
    resource_type: NotRequired[ResourceTypeContactOrStr]
    resource_id: NotRequired[str]
