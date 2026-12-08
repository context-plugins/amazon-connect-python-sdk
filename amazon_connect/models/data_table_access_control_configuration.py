from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .primary_attribute_access_control_configuration_item import (
    PrimaryAttributeAccessControlConfigurationItem,
    PrimaryAttributeAccessControlConfigurationItemDict,
)


class DataTableAccessControlConfiguration(SdkBaseModel):
    primary_attribute_access_control_configuration: Optional[PrimaryAttributeAccessControlConfigurationItem] = Field(
        default=UNSET, alias="PrimaryAttributeAccessControlConfiguration"
    )


class DataTableAccessControlConfigurationDict(TypedDict):
    primary_attribute_access_control_configuration: NotRequired[PrimaryAttributeAccessControlConfigurationItemDict]
