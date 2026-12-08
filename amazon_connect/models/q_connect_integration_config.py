from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QConnectIntegrationConfig(SdkBaseModel):
    knowledge_base_arn: str = Field(alias="knowledgeBaseArn")


class QConnectIntegrationConfigDict(TypedDict):
    knowledge_base_arn: str
