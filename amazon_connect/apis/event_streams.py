from __future__ import annotations

from typing import Any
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
from ..errors.create_event_stream_error import CreateEventStreamErrorBody, create_event_stream_error_mapper
from ..errors.delete_event_stream_error import DeleteEventStreamErrorBody, delete_event_stream_error_mapper
from ..errors.get_event_stream_error import GetEventStreamErrorBody, get_event_stream_error_mapper
from ..errors.list_event_streams_error import ListEventStreamsErrorBody, list_event_streams_error_mapper
from ..models.create_event_stream_response import CreateEventStreamResponse
from ..models.domains_event_streams_request import DomainsEventStreamsRequest, DomainsEventStreamsRequestDict
from ..models.get_event_stream_response import GetEventStreamResponse
from ..models.list_event_streams_response import ListEventStreamsResponse
from ..server.server import Server


class EventStreams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventStreamsWithRawResponse(client, server, auth)

    def create_event_stream(
        self,
        domain_name: str,
        event_stream_name: str,
        *,
        body: DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateEventStreamResponse:
        """Creates an event stream, which is a subscription to real-time events, such as when profiles are created and
        updated through Connect Customer Customer Profiles. Each event stream can be associated with only one Kinesis
        Data Stream destination in the same region and Amazon Web Services account as the customer profiles domain

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream.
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
            self._with_raw_response.create_event_stream(
                domain_name, event_stream_name, body=body, request_options=request_options
            ),
        )

    def delete_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disables and deletes the specified event stream.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_event_stream(domain_name, event_stream_name, request_options=request_options)
        )

    def get_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetEventStreamResponse:
        """Returns information about the specified event stream in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream provided during create operations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_event_stream(domain_name, event_stream_name, request_options=request_options)
        )

    def list_event_streams(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventStreamsResponse:
        """Returns a list of all the event streams in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_event_streams(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> EventStreamsWithRawResponse:
        return self._with_raw_response


class AsyncEventStreams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventStreamsWithRawResponse(client, server, auth)

    async def create_event_stream(
        self,
        domain_name: str,
        event_stream_name: str,
        *,
        body: DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateEventStreamResponse:
        """Creates an event stream, which is a subscription to real-time events, such as when profiles are created and
        updated through Connect Customer Customer Profiles. Each event stream can be associated with only one Kinesis
        Data Stream destination in the same region and Amazon Web Services account as the customer profiles domain

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream.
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
            await self._with_raw_response.create_event_stream(
                domain_name, event_stream_name, body=body, request_options=request_options
            ),
        )

    async def delete_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Disables and deletes the specified event stream.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_event_stream(
                domain_name, event_stream_name, request_options=request_options
            ),
        )

    async def get_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetEventStreamResponse:
        """Returns information about the specified event stream in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream provided during create operations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_event_stream(
                domain_name, event_stream_name, request_options=request_options
            ),
        )

    async def list_event_streams(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventStreamsResponse:
        """Returns a list of all the event streams in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_streams(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncEventStreamsWithRawResponse:
        return self._with_raw_response


class EventStreamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_stream(
        self,
        domain_name: str,
        event_stream_name: str,
        *,
        body: DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventStreamResponse, CreateEventStreamErrorBody]:
        """Creates an event stream, which is a subscription to real-time events, such as when profiles are created and
        updated through Connect Customer Customer Profiles. Each event stream can be associated with only one Kinesis
        Data Stream destination in the same region and Amazon Web Services account as the customer profiles domain

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams/{EventStreamName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventStreamName", event_stream_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateEventStreamResponse],
            error_mapper=create_event_stream_error_mapper,
            request_options=request_options,
        )

    def delete_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEventStreamErrorBody]:
        """Disables and deletes the specified event stream.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams/{EventStreamName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventStreamName", event_stream_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_event_stream_error_mapper,
            request_options=request_options,
        )

    def get_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventStreamResponse, GetEventStreamErrorBody]:
        """Returns information about the specified event stream in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream provided during create operations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams/{EventStreamName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventStreamName", event_stream_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetEventStreamResponse],
            error_mapper=get_event_stream_error_mapper,
            request_options=request_options,
        )

    def list_event_streams(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventStreamsResponse, ListEventStreamsErrorBody]:
        """Returns a list of all the event streams in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventStreamsResponse],
            error_mapper=list_event_streams_error_mapper,
            request_options=request_options,
        )


class AsyncEventStreamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_stream(
        self,
        domain_name: str,
        event_stream_name: str,
        *,
        body: DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateEventStreamResponse, CreateEventStreamErrorBody]:
        """Creates an event stream, which is a subscription to real-time events, such as when profiles are created and
        updated through Connect Customer Customer Profiles. Each event stream can be associated with only one Kinesis
        Data Stream destination in the same region and Amazon Web Services account as the customer profiles domain

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams/{EventStreamName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventStreamName", event_stream_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsEventStreamsRequest | DomainsEventStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateEventStreamResponse],
            error_mapper=create_event_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteEventStreamErrorBody]:
        """Disables and deletes the specified event stream.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams/{EventStreamName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventStreamName", event_stream_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_event_stream_error_mapper,
            request_options=request_options,
        )

    async def get_event_stream(
        self, domain_name: str, event_stream_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetEventStreamResponse, GetEventStreamErrorBody]:
        """Returns information about the specified event stream in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            event_stream_name: The name of the event stream provided during create operations.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams/{EventStreamName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("EventStreamName", event_stream_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetEventStreamResponse],
            error_mapper=get_event_stream_error_mapper,
            request_options=request_options,
        )

    async def list_event_streams(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventStreamsResponse, ListEventStreamsErrorBody]:
        """Returns a list of all the event streams in a specific domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/event-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventStreamsResponse],
            error_mapper=list_event_streams_error_mapper,
            request_options=request_options,
        )
