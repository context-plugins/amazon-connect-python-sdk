from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsIntegrationsRequest(SdkBaseModel):
    uri: str = Field(alias="Uri")
    """The URI of the S3 bucket or any other type of data source."""


class DomainsIntegrationsRequestDict(TypedDict):
    uri: str
