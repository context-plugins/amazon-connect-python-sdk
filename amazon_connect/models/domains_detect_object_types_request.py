from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DomainsDetectObjectTypesRequest(SdkBaseModel):
    objects: list[str] = Field(alias="Objects")
    """A string that is serialized from a JSON object."""


class DomainsDetectObjectTypesRequestDict(TypedDict):
    objects: list[str]
