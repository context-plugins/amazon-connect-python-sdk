from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactAttributesRequest(SdkBaseModel):
    initial_contact_id: str = Field(alias="InitialContactId")
    """The identifier of the contact. This is the identifier of the contact associated with the first interaction with
    the contact center."""

    instance_id: str = Field(alias="InstanceId")
    """The identifier of the Connect Customer instance. You can find the instance ID in the Amazon Resource Name (ARN)
    of the instance."""

    attributes: dict[str, str] = Field(alias="Attributes")
    """The Connect Customer attributes. These attributes can be accessed in flows just like any other contact
    attributes. You can have up to 32,768 UTF-8 bytes across all attributes for a contact. Attribute keys can include
    only alphanumeric, dash, and underscore characters. In the Set contact attributes block, when the attributes for a
    contact exceed 32 KB, the contact is routed down the Error branch of the flow. As a mitigation, consider the
    following options: Remove unnecessary attributes by setting their values to empty. If the attributes are only used
    in one flow and don't need to be referred to"""


class ContactAttributesRequestDict(TypedDict):
    initial_contact_id: str
    instance_id: str
    attributes: dict[str, str]
