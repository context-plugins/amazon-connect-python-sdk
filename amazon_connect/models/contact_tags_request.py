from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactTagsRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The identifier of the contact in this instance of Connect Customer."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    tags: dict[str, str] = Field(alias="Tags")
    """The tags to be assigned to the contact resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.
    Authorization is not supported by this tag."""


class ContactTagsRequestDict(TypedDict):
    contact_id: str
    instance_id: str
    tags: dict[str, str]
