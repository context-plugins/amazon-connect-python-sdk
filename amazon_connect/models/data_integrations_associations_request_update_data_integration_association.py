from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .execution_configuration import ExecutionConfiguration, ExecutionConfigurationDict


class DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation(SdkBaseModel):
    execution_configuration: ExecutionConfiguration = Field(alias="ExecutionConfiguration")


class DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict(TypedDict):
    execution_configuration: ExecutionConfigurationDict
