from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .distribution import Distribution, DistributionDict


class AgentConfig(SdkBaseModel):
    distributions: list[Distribution] = Field(alias="Distributions")
    """Information about traffic distributions."""


class AgentConfigDict(TypedDict):
    distributions: list[DistributionDict]
