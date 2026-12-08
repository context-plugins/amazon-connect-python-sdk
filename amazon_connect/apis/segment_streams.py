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
from ..errors.associate_stream_for_segments_error import (
    AssociateStreamForSegmentsErrorBody,
    associate_stream_for_segments_error_mapper,
)
from ..errors.disassociate_stream_for_segments_error import (
    DisassociateStreamForSegmentsErrorBody,
    disassociate_stream_for_segments_error_mapper,
)
from ..errors.get_stream_for_segments_error import GetStreamForSegmentsErrorBody, get_stream_for_segments_error_mapper
from ..models.disassociate_stream_for_segments_response import DisassociateStreamForSegmentsResponse
from ..models.domains_segment_streams_request import DomainsSegmentStreamsRequest, DomainsSegmentStreamsRequestDict
from ..models.get_stream_for_segments_response import GetStreamForSegmentsResponse
from ..server.server import Server


class SegmentStreams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SegmentStreamsWithRawResponse(client, server, auth)

    def associate_stream_for_segments(
        self,
        domain_name: str,
        *,
        body: DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates an Amazon Kinesis data stream to receive segment membership events for a given domain. This is a
        domain-level configuration that applies to all segment subscriptions within the domain. A domain can have only
        one associated stream at a time.

        Args:
            domain_name: The unique name of the domain.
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
            self._with_raw_response.associate_stream_for_segments(
                domain_name, body=body, request_options=request_options
            ),
        )

    def disassociate_stream_for_segments(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DisassociateStreamForSegmentsResponse:
        """Disassociates the Amazon Kinesis data stream configured for segment membership events. All active segment
        subscriptions delivering events to this stream are eventually stopped.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_stream_for_segments(domain_name, request_options=request_options)
        )

    def get_stream_for_segments(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStreamForSegmentsResponse:
        """Returns information about the segment membership event stream configured for a specific domain, including the
        stream state and associated segments.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_stream_for_segments(domain_name, request_options=request_options))

    @property
    def with_raw_response(self) -> SegmentStreamsWithRawResponse:
        return self._with_raw_response


class AsyncSegmentStreams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSegmentStreamsWithRawResponse(client, server, auth)

    async def associate_stream_for_segments(
        self,
        domain_name: str,
        *,
        body: DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates an Amazon Kinesis data stream to receive segment membership events for a given domain. This is a
        domain-level configuration that applies to all segment subscriptions within the domain. A domain can have only
        one associated stream at a time.

        Args:
            domain_name: The unique name of the domain.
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
            await self._with_raw_response.associate_stream_for_segments(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def disassociate_stream_for_segments(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DisassociateStreamForSegmentsResponse:
        """Disassociates the Amazon Kinesis data stream configured for segment membership events. All active segment
        subscriptions delivering events to this stream are eventually stopped.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_stream_for_segments(domain_name, request_options=request_options)
        )

    async def get_stream_for_segments(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetStreamForSegmentsResponse:
        """Returns information about the segment membership event stream configured for a specific domain, including the
        stream state and associated segments.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stream_for_segments(domain_name, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSegmentStreamsWithRawResponse:
        return self._with_raw_response


class SegmentStreamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_stream_for_segments(
        self,
        domain_name: str,
        *,
        body: DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateStreamForSegmentsErrorBody]:
        """Associates an Amazon Kinesis data stream to receive segment membership events for a given domain. This is a
        domain-level configuration that applies to all segment subscriptions within the domain. A domain can have only
        one associated stream at a time.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/segment-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=associate_stream_for_segments_error_mapper,
            request_options=request_options,
        )

    def disassociate_stream_for_segments(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateStreamForSegmentsResponse, DisassociateStreamForSegmentsErrorBody]:
        """Disassociates the Amazon Kinesis data stream configured for segment membership events. All active segment
        subscriptions delivering events to this stream are eventually stopped.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/segment-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateStreamForSegmentsResponse],
            error_mapper=disassociate_stream_for_segments_error_mapper,
            request_options=request_options,
        )

    def get_stream_for_segments(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamForSegmentsResponse, GetStreamForSegmentsErrorBody]:
        """Returns information about the segment membership event stream configured for a specific domain, including the
        stream state and associated segments.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/segment-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamForSegmentsResponse],
            error_mapper=get_stream_for_segments_error_mapper,
            request_options=request_options,
        )


class AsyncSegmentStreamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_stream_for_segments(
        self,
        domain_name: str,
        *,
        body: DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AssociateStreamForSegmentsErrorBody]:
        """Associates an Amazon Kinesis data stream to receive segment membership events for a given domain. This is a
        domain-level configuration that applies to all segment subscriptions within the domain. A domain can have only
        one associated stream at a time.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/segment-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsSegmentStreamsRequest | DomainsSegmentStreamsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=associate_stream_for_segments_error_mapper,
            request_options=request_options,
        )

    async def disassociate_stream_for_segments(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateStreamForSegmentsResponse, DisassociateStreamForSegmentsErrorBody]:
        """Disassociates the Amazon Kinesis data stream configured for segment membership events. All active segment
        subscriptions delivering events to this stream are eventually stopped.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/segment-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateStreamForSegmentsResponse],
            error_mapper=disassociate_stream_for_segments_error_mapper,
            request_options=request_options,
        )

    async def get_stream_for_segments(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamForSegmentsResponse, GetStreamForSegmentsErrorBody]:
        """Returns information about the segment membership event stream configured for a specific domain, including the
        stream state and associated segments.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/segment-streams"),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamForSegmentsResponse],
            error_mapper=get_stream_for_segments_error_mapper,
            request_options=request_options,
        )
