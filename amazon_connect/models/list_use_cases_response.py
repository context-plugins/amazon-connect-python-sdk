from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .use_case import UseCase, UseCaseDict


class ListUseCasesResponse(SdkBaseModel):
    use_case_summary_list: Optional[list[UseCase]] = Field(default=UNSET, alias="UseCaseSummaryList")
    """The use cases."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListUseCasesResponseDict(TypedDict):
    use_case_summary_list: NotRequired[list[UseCaseDict]]
    next_token: NotRequired[str]
