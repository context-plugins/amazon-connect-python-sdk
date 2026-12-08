from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SignInDistribution(SdkBaseModel):
    region: str = Field(alias="Region")
    """The Amazon Web Services Region of the sign in distribution."""

    enabled: bool = Field(alias="Enabled")
    """Whether sign in distribution is enabled."""


class SignInDistributionDict(TypedDict):
    region: str
    enabled: bool
