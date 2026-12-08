from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SalesforceSourceProperties(SdkBaseModel):
    object_: str = Field(alias="Object")
    """The object specified in the Salesforce flow source."""

    enable_dynamic_field_update: Optional[bool] = Field(default=UNSET, alias="EnableDynamicFieldUpdate")
    """The flag that enables dynamic fetching of new (recently added) fields in the Salesforce objects while running a
    flow."""

    include_deleted_records: Optional[bool] = Field(default=UNSET, alias="IncludeDeletedRecords")
    """Indicates whether Amazon AppFlow includes deleted files in the flow run."""


class SalesforceSourcePropertiesDict(TypedDict):
    object_: str
    enable_dynamic_field_update: NotRequired[bool]
    include_deleted_records: NotRequired[bool]
