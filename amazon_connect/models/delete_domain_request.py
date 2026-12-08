from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDomainRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain you want to delete."""


class DeleteDomainRequestDict(TypedDict):
    domain_id: str
