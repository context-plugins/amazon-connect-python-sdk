from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.echo_reduction import EchoReductionOrStr


class AudioFeatures(SdkBaseModel):
    echo_reduction: Optional[EchoReductionOrStr] = Field(default=UNSET, alias="EchoReduction")
    """Makes echo reduction available to clients who connect to the meeting."""


class AudioFeaturesDict(TypedDict):
    echo_reduction: NotRequired[EchoReductionOrStr]
