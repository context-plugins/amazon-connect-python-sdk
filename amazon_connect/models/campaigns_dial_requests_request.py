from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dial_request import DialRequest, DialRequestDict


class CampaignsDialRequestsRequest(SdkBaseModel):
    dial_requests: list[DialRequest] = Field(alias="dialRequests")


class CampaignsDialRequestsRequestDict(TypedDict):
    dial_requests: list[DialRequestDict]
