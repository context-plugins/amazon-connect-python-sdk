from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonConnectServiceContactFlowsApi(str, Enum):
    """The type of the flow. For descriptions of the available types, see Choose a flow type in the Connect Customer
    Administrator Guide."""

    CONTACT_FLOW = "CONTACT_FLOW"
    CUSTOMER_QUEUE = "CUSTOMER_QUEUE"
    CUSTOMER_HOLD = "CUSTOMER_HOLD"
    CUSTOMER_WHISPER = "CUSTOMER_WHISPER"
    AGENT_HOLD = "AGENT_HOLD"
    AGENT_WHISPER = "AGENT_WHISPER"
    OUTBOUND_WHISPER = "OUTBOUND_WHISPER"
    AGENT_TRANSFER = "AGENT_TRANSFER"
    QUEUE_TRANSFER = "QUEUE_TRANSFER"
    CAMPAIGN = "CAMPAIGN"

    __str__ = str.__str__


TypeAmazonConnectServiceContactFlowsApiOrStr: TypeAlias = Annotated[
    TypeAmazonConnectServiceContactFlowsApi | str, open_enum_validator(TypeAmazonConnectServiceContactFlowsApi)
]
