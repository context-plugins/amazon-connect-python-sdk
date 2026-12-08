from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connector_type import ConnectorTypeOrStr
from .incremental_pull_config import IncrementalPullConfig, IncrementalPullConfigDict
from .source_connector_properties import SourceConnectorProperties, SourceConnectorPropertiesDict


class SourceFlowConfig(SdkBaseModel):
    connector_profile_name: Optional[str] = Field(default=UNSET, alias="ConnectorProfileName")
    """The name of the AppFlow connector profile. This name must be unique for each connector profile in the AWS
    account."""

    connector_type: ConnectorTypeOrStr = Field(alias="ConnectorType")
    """The type of connector, such as Salesforce, Marketo, and so on."""

    incremental_pull_config: Optional[IncrementalPullConfig] = Field(default=UNSET, alias="IncrementalPullConfig")
    source_connector_properties: SourceConnectorProperties = Field(alias="SourceConnectorProperties")


class SourceFlowConfigDict(TypedDict):
    connector_profile_name: NotRequired[str]
    connector_type: ConnectorTypeOrStr
    incremental_pull_config: NotRequired[IncrementalPullConfigDict]
    source_connector_properties: SourceConnectorPropertiesDict
