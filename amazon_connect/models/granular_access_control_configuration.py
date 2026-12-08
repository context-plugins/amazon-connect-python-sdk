from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_table_access_control_configuration import (
    DataTableAccessControlConfiguration,
    DataTableAccessControlConfigurationDict,
)


class GranularAccessControlConfiguration(SdkBaseModel):
    data_table_access_control_configuration: Optional[DataTableAccessControlConfiguration] = Field(
        default=UNSET, alias="DataTableAccessControlConfiguration"
    )


class GranularAccessControlConfigurationDict(TypedDict):
    data_table_access_control_configuration: NotRequired[DataTableAccessControlConfigurationDict]
