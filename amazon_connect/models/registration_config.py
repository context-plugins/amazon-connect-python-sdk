from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegistrationConfig(SdkBaseModel):
    duplicate_registration_action: Optional[str] = Field(default=UNSET, alias="DuplicateRegistrationAction")
    """The action to take when a fraudster is identified as a duplicate. The default action is SKIP, which skips
    registering the duplicate fraudster. Setting the value to REGISTER_AS_NEW always registers a new fraudster into the
    specified domain."""

    fraudster_similarity_threshold: Optional[int] = Field(default=UNSET, alias="FraudsterSimilarityThreshold")
    """The minimum similarity score between the new and old fraudsters in order to consider the new fraudster a
    duplicate."""

    watchlist_ids: Optional[list[str]] = Field(default=UNSET, alias="WatchlistIds")
    """The identifiers of watchlists that a fraudster is registered to. If a watchlist isn't provided, the fraudsters
    are registered to the default watchlist."""


class RegistrationConfigDict(TypedDict):
    duplicate_registration_action: NotRequired[str]
    fraudster_similarity_threshold: NotRequired[int]
    watchlist_ids: NotRequired[list[str]]
