from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_configuration import ExecutionConfiguration, ExecutionConfigurationDict


class DataIntegrationsAssociationsRequest(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The identifier for the client that is associated with the DataIntegration association."""

    object_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="ObjectConfiguration")
    destination_uri: Optional[str] = Field(default=UNSET, alias="DestinationURI")
    """The URI of the data destination."""

    client_association_metadata: Optional[dict[str, str]] = Field(default=UNSET, alias="ClientAssociationMetadata")
    """The mapping of metadata to be extracted from the data."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided,
    the Amazon Web Services SDK populates this field. For more information about idempotency, see Making retries safe
    with idempotent APIs."""

    execution_configuration: Optional[ExecutionConfiguration] = Field(default=UNSET, alias="ExecutionConfiguration")


class DataIntegrationsAssociationsRequestDict(TypedDict):
    client_id: NotRequired[str]
    object_configuration: NotRequired[dict[str, Any]]
    destination_uri: NotRequired[str]
    client_association_metadata: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
    execution_configuration: NotRequired[ExecutionConfigurationDict]
