from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EvaluationNote(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The note for an item (section or question) in a contact evaluation. Even though a note in an evaluation can have
    up to 3072 chars, there is also a limit on the total number of chars for all the notes in the evaluation combined.
    Assuming there are N questions in the evaluation being submitted, then the max char limit for all notes combined is
    N x 1024."""


class EvaluationNoteDict(TypedDict):
    value: NotRequired[str]
