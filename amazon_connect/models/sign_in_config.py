from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sign_in_distribution import SignInDistribution, SignInDistributionDict


class SignInConfig(SdkBaseModel):
    distributions: list[SignInDistribution] = Field(alias="Distributions")
    """Information about traffic distributions."""


class SignInConfigDict(TypedDict):
    distributions: list[SignInDistributionDict]
