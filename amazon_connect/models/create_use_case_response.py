from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateUseCaseResponse(SdkBaseModel):
    use_case_id: Optional[str] = Field(default=UNSET, alias="UseCaseId")
    """The identifier of the use case."""

    use_case_arn: Optional[str] = Field(default=UNSET, alias="UseCaseArn")
    """The Amazon Resource Name (ARN) for the use case."""


class CreateUseCaseResponseDict(TypedDict):
    use_case_id: NotRequired[str]
    use_case_arn: NotRequired[str]
