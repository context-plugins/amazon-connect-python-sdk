from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteFraudsterRequest(SdkBaseModel):
    domain_id: str = Field(alias="DomainId")
    """The identifier of the domain that contains the fraudster."""

    fraudster_id: str = Field(alias="FraudsterId")
    """The identifier of the fraudster you want to delete."""


class DeleteFraudsterRequestDict(TypedDict):
    domain_id: str
    fraudster_id: str
