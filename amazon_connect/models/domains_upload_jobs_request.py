from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .object_type_field import ObjectTypeField, ObjectTypeFieldDict


class DomainsUploadJobsRequest(SdkBaseModel):
    display_name: str = Field(alias="DisplayName")
    """The unique name of the upload job. Could be a file name to identify the upload job."""

    fields: dict[str, ObjectTypeField] = Field(alias="Fields")
    """The mapping between CSV Columns and Profile Object attributes. A map of the name and ObjectType field."""

    unique_key: str = Field(alias="UniqueKey")
    """The unique key columns for de-duping the profiles used to map data to the profile."""

    data_expiry: Optional[int] = Field(default=UNSET, alias="DataExpiry")
    """The expiry duration for the profiles ingested with the job. If not provided, the system default of 2 weeks is
    used."""


class DomainsUploadJobsRequestDict(TypedDict):
    display_name: str
    fields: dict[str, ObjectTypeFieldDict]
    unique_key: str
    data_expiry: NotRequired[int]
