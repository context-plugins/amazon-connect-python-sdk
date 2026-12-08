from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_application import TypeApplicationOrStr


class Application(SdkBaseModel):
    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """Namespace of the application that you want to give access to."""

    application_permissions: Optional[list[str]] = Field(default=UNSET, alias="ApplicationPermissions")
    """The permissions that the agent is granted on the application. For third-party applications, only the ACCESS
    permission is supported. For MCP Servers, the permissions are tool Identifiers accepted by MCP Server."""

    type_: Optional[TypeApplicationOrStr] = Field(default=UNSET, alias="Type")
    """Type of Application."""


class ApplicationDict(TypedDict):
    namespace: NotRequired[str]
    application_permissions: NotRequired[list[str]]
    type_: NotRequired[TypeApplicationOrStr]
