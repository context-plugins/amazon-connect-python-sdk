from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_amazon_connect_service_operations_api import NameAmazonConnectServiceOperationsApiOrStr


class RecommenderRecipe(SdkBaseModel):
    name: Optional[NameAmazonConnectServiceOperationsApiOrStr] = UNSET
    """The name of the recommender recipe."""

    description: Optional[str] = UNSET
    """A description of the recommender recipe's purpose and functionality."""


class RecommenderRecipeDict(TypedDict):
    name: NotRequired[NameAmazonConnectServiceOperationsApiOrStr]
    description: NotRequired[str]
