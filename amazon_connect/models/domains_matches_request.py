from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.match_type_amazon_connect_service_operations_api import MatchTypeAmazonConnectServiceOperationsApiOrStr


class DomainsMatchesRequest(SdkBaseModel):
    match_type: MatchTypeAmazonConnectServiceOperationsApiOrStr = Field(alias="MatchType")
    """Specify the type of matching to get similar profiles for."""

    search_key: str = Field(alias="SearchKey")
    """The string indicating the search key to be used."""

    search_value: str = Field(alias="SearchValue")
    """The string based on SearchKey to be searched for similar profiles."""


class DomainsMatchesRequestDict(TypedDict):
    match_type: MatchTypeAmazonConnectServiceOperationsApiOrStr
    search_key: str
    search_value: str
