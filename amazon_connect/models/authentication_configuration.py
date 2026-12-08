from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AuthenticationConfiguration(SdkBaseModel):
    acceptance_threshold: int = Field(alias="AcceptanceThreshold")
    """The minimum threshold needed to successfully authenticate a speaker."""


class AuthenticationConfigurationDict(TypedDict):
    acceptance_threshold: int
