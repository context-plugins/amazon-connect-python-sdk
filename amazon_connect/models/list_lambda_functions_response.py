from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLambdaFunctionsResponse(SdkBaseModel):
    lambda_functions: Optional[list[str]] = Field(default=UNSET, alias="LambdaFunctions")
    """The Lambdafunction ARNs associated with the specified instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListLambdaFunctionsResponseDict(TypedDict):
    lambda_functions: NotRequired[list[str]]
    next_token: NotRequired[str]
