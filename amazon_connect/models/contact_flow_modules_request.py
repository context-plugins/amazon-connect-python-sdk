from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_invocation_configuration import ExternalInvocationConfiguration, ExternalInvocationConfigurationDict


class ContactFlowModulesRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the flow module."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the flow module."""

    content: str = Field(alias="Content")
    """The JSON string that represents the content of the flow. For an example, see Example flow in Connect Customer
    Flow language."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1",
    "key2":"value2"} }."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    settings: Optional[str] = Field(default=UNSET, alias="Settings")
    """The configuration settings for the flow module."""

    external_invocation_configuration: Optional[ExternalInvocationConfiguration] = Field(
        default=UNSET, alias="ExternalInvocationConfiguration"
    )


class ContactFlowModulesRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    content: str
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    settings: NotRequired[str]
    external_invocation_configuration: NotRequired[ExternalInvocationConfigurationDict]
