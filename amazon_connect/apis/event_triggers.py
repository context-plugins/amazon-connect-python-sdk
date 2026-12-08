from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_event_trigger_error import CreateEventTriggerErrorBody, create_event_trigger_error_mapper
from ..errors.delete_event_trigger_error import DeleteEventTriggerErrorBody, delete_event_trigger_error_mapper
from ..errors.get_event_trigger_error import GetEventTriggerErrorBody, get_event_trigger_error_mapper
from ..errors.list_event_triggers_error import ListEventTriggersErrorBody, list_event_triggers_error_mapper
from ..errors.update_event_trigger_error import UpdateEventTriggerErrorBody, update_event_trigger_error_mapper
from ..models.create_event_trigger_response import CreateEventTriggerResponse
from ..models.delete_event_trigger_response import DeleteEventTriggerResponse
from ..models.domains_event_triggers_request import DomainsEventTriggersRequest, DomainsEventTriggersRequestDict
from ..models.domains_event_triggers_request_update_event_trigger import (
    DomainsEventTriggersRequestUpdateEventTrigger,
    DomainsEventTriggersRequestUpdateEventTriggerDict,
)
from ..models.get_event_trigger_response import GetEventTriggerResponse
from ..models.list_event_triggers_response import ListEventTriggersResponse
from ..models.update_event_trigger_response import UpdateEventTriggerResponse
from ..server.server import Server


class EventTriggers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventTriggersWithRawResponse(client, server, auth)

    def create_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEventTriggerResponse:
        """Creates an event trigger, which specifies the rules when to perform action based on customer's ingested data.
        Each event stream can be associated with only one integration in the same region and AWS account as the event
        stream.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_event_trigger(
                domain_name, event_trigger_name, body=body, request_options=request_options
            ),
        )

    def delete_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteEventTriggerResponse:
        """Disable and deletes the Event Trigger. You cannot delete an Event Trigger with an active Integration
        associated.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_event_trigger(
                domain_name, event_trigger_name, request_options=request_options
            ),
        )

    def get_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEventTriggerResponse:
        """Get a specific Event Trigger from the domain.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_event_trigger(domain_name, event_trigger_name, request_options=request_options)
        )

    def list_event_triggers(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventTriggersResponse:
        """List all Event Triggers under a domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token to use with ListEventTriggers.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_event_triggers(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: (
            DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateEventTriggerResponse:
        """Update the properties of an Event Trigger.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_event_trigger(
                domain_name, event_trigger_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EventTriggersWithRawResponse:
        return self._with_raw_response


class AsyncEventTriggers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventTriggersWithRawResponse(client, server, auth)

    async def create_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEventTriggerResponse:
        """Creates an event trigger, which specifies the rules when to perform action based on customer's ingested data.
        Each event stream can be associated with only one integration in the same region and AWS account as the event
        stream.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_event_trigger(
                domain_name, event_trigger_name, body=body, request_options=request_options
            ),
        )

    async def delete_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteEventTriggerResponse:
        """Disable and deletes the Event Trigger. You cannot delete an Event Trigger with an active Integration
        associated.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_event_trigger(
                domain_name, event_trigger_name, request_options=request_options
            ),
        )

    async def get_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEventTriggerResponse:
        """Get a specific Event Trigger from the domain.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_event_trigger(
                domain_name, event_trigger_name, request_options=request_options
            ),
        )

    async def list_event_triggers(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventTriggersResponse:
        """List all Event Triggers under a domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token to use with ListEventTriggers.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_triggers(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: (
            DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateEventTriggerResponse:
        """Update the properties of an Event Trigger.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_event_trigger(
                domain_name, event_trigger_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEventTriggersWithRawResponse:
        return self._with_raw_response


class EventTriggersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventTriggerResponse, CreateEventTriggerErrorBody]:
        """Creates an event trigger, which specifies the rules when to perform action based on customer's ingested data.
        Each event stream can be associated with only one integration in the same region and AWS account as the event
        stream.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEventTriggerResponse],
            error_mapper=create_event_trigger_error_mapper,
            request_options=request_options,
        )

    def delete_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteEventTriggerResponse, DeleteEventTriggerErrorBody]:
        """Disable and deletes the Event Trigger. You cannot delete an Event Trigger with an active Integration
        associated.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteEventTriggerResponse],
            error_mapper=delete_event_trigger_error_mapper,
            request_options=request_options,
        )

    def get_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventTriggerResponse, GetEventTriggerErrorBody]:
        """Get a specific Event Trigger from the domain.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEventTriggerResponse],
            error_mapper=get_event_trigger_error_mapper,
            request_options=request_options,
        )

    def list_event_triggers(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventTriggersResponse, ListEventTriggersErrorBody]:
        """List all Event Triggers under a domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token to use with ListEventTriggers.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventTriggersResponse],
            error_mapper=list_event_triggers_error_mapper,
            request_options=request_options,
        )

    def update_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: (
            DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEventTriggerResponse, UpdateEventTriggerErrorBody]:
        """Update the properties of an Event Trigger.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateEventTriggerResponse],
            error_mapper=update_event_trigger_error_mapper,
            request_options=request_options,
        )


class AsyncEventTriggersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventTriggerResponse, CreateEventTriggerErrorBody]:
        """Creates an event trigger, which specifies the rules when to perform action based on customer's ingested data.
        Each event stream can be associated with only one integration in the same region and AWS account as the event
        stream.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsEventTriggersRequest | DomainsEventTriggersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEventTriggerResponse],
            error_mapper=create_event_trigger_error_mapper,
            request_options=request_options,
        )

    async def delete_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteEventTriggerResponse, DeleteEventTriggerErrorBody]:
        """Disable and deletes the Event Trigger. You cannot delete an Event Trigger with an active Integration
        associated.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteEventTriggerResponse],
            error_mapper=delete_event_trigger_error_mapper,
            request_options=request_options,
        )

    async def get_event_trigger(
        self, domain_name: str, event_trigger_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventTriggerResponse, GetEventTriggerErrorBody]:
        """Get a specific Event Trigger from the domain.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEventTriggerResponse],
            error_mapper=get_event_trigger_error_mapper,
            request_options=request_options,
        )

    async def list_event_triggers(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventTriggersResponse, ListEventTriggersErrorBody]:
        """List all Event Triggers under a domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token to use with ListEventTriggers.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventTriggersResponse],
            error_mapper=list_event_triggers_error_mapper,
            request_options=request_options,
        )

    async def update_event_trigger(
        self,
        domain_name: str,
        event_trigger_name: str,
        *,
        body: (
            DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateEventTriggerResponse, UpdateEventTriggerErrorBody]:
        """Update the properties of an Event Trigger.

        Args:
            domain_name: The unique name of the domain.
            event_trigger_name: The unique name of the event trigger.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/event-triggers/{EventTriggerName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventTriggerName", event_trigger_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsEventTriggersRequestUpdateEventTrigger | DomainsEventTriggersRequestUpdateEventTriggerDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateEventTriggerResponse],
            error_mapper=update_event_trigger_error_mapper,
            request_options=request_options,
        )
