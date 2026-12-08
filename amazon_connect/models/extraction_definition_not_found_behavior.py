from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.behavior_amazon_connect_service_extraction_definitions_api import (
    BehaviorAmazonConnectServiceExtractionDefinitionsApiOrStr,
)


class ExtractionDefinitionNotFoundBehavior(SdkBaseModel):
    behavior: BehaviorAmazonConnectServiceExtractionDefinitionsApiOrStr = Field(alias="Behavior")
    """The behavior type. USE_DEFAULT_VALUE returns the specified default value. OMIT excludes the field from the
    output."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value to use when the behavior is USE_DEFAULT_VALUE."""


class ExtractionDefinitionNotFoundBehaviorDict(TypedDict):
    behavior: BehaviorAmazonConnectServiceExtractionDefinitionsApiOrStr
    default_value: NotRequired[str]
