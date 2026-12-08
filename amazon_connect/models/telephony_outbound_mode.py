from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .predictive_config import PredictiveConfig, PredictiveConfigDict
from .preview_config import PreviewConfig, PreviewConfigDict
from .progressive_config import ProgressiveConfig, ProgressiveConfigDict


class TelephonyOutboundMode(SdkBaseModel):
    """Exactly one member is set."""

    progressive: Optional[ProgressiveConfig] = UNSET
    predictive: Optional[PredictiveConfig] = UNSET
    agentless: Optional[dict[str, Any]] = UNSET
    preview: Optional[PreviewConfig] = UNSET


class TelephonyOutboundModeDict(TypedDict):
    progressive: NotRequired[ProgressiveConfigDict]
    predictive: NotRequired[PredictiveConfigDict]
    agentless: NotRequired[dict[str, Any]]
    preview: NotRequired[PreviewConfigDict]
