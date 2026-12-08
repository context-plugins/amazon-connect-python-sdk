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
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_speaker_error import DeleteSpeakerErrorBody, delete_speaker_error_mapper
from ..errors.describe_speaker_error import DescribeSpeakerErrorBody, describe_speaker_error_mapper
from ..errors.list_speakers_error import ListSpeakersErrorBody, list_speakers_error_mapper
from ..models.enums.x_amz_target_amazon_connect_service_speaker_api import XAmzTargetAmazonConnectServiceSpeakerApiOrStr
from ..models.enums.x_amz_target_describe_speaker import XAmzTargetDescribeSpeakerOrStr
from ..models.enums.x_amz_target_list_speakers import XAmzTargetListSpeakersOrStr
from ..server.server import Server


class SpeakerApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SpeakerApiWithRawResponse(client, server, auth)

    def delete_speaker(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified speaker from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_speaker(x_amz_target, request_options=request_options))

    def describe_speaker(
        self, x_amz_target: XAmzTargetDescribeSpeakerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified speaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_speaker(x_amz_target, request_options=request_options))

    def list_speakers(
        self, x_amz_target: XAmzTargetListSpeakersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all speakers in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_speakers(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SpeakerApiWithRawResponse:
        return self._with_raw_response


class AsyncSpeakerApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSpeakerApiWithRawResponse(client, server, auth)

    async def delete_speaker(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified speaker from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_speaker(x_amz_target, request_options=request_options))

    async def describe_speaker(
        self, x_amz_target: XAmzTargetDescribeSpeakerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified speaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_speaker(x_amz_target, request_options=request_options))

    async def list_speakers(
        self, x_amz_target: XAmzTargetListSpeakersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all speakers in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_speakers(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSpeakerApiWithRawResponse:
        return self._with_raw_response


class SpeakerApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_speaker(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSpeakerErrorBody]:
        """Deletes the specified speaker from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteSpeaker"),
            headers=[
                param[XAmzTargetAmazonConnectServiceSpeakerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_speaker_error_mapper,
            request_options=request_options,
        )

    def describe_speaker(
        self, x_amz_target: XAmzTargetDescribeSpeakerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSpeakerErrorBody]:
        """Describes the specified speaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeSpeaker"),
            headers=[
                param[XAmzTargetDescribeSpeakerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_speaker_error_mapper,
            request_options=request_options,
        )

    def list_speakers(
        self, x_amz_target: XAmzTargetListSpeakersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSpeakersErrorBody]:
        """Lists all speakers in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListSpeakers"),
            headers=[
                param[XAmzTargetListSpeakersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_speakers_error_mapper,
            request_options=request_options,
        )


class AsyncSpeakerApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_speaker(
        self,
        x_amz_target: XAmzTargetAmazonConnectServiceSpeakerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSpeakerErrorBody]:
        """Deletes the specified speaker from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteSpeaker"),
            headers=[
                param[XAmzTargetAmazonConnectServiceSpeakerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_speaker_error_mapper,
            request_options=request_options,
        )

    async def describe_speaker(
        self, x_amz_target: XAmzTargetDescribeSpeakerOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeSpeakerErrorBody]:
        """Describes the specified speaker.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeSpeaker"),
            headers=[
                param[XAmzTargetDescribeSpeakerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_speaker_error_mapper,
            request_options=request_options,
        )

    async def list_speakers(
        self, x_amz_target: XAmzTargetListSpeakersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSpeakersErrorBody]:
        """Lists all speakers in a specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListSpeakers"),
            headers=[
                param[XAmzTargetListSpeakersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_speakers_error_mapper,
            request_options=request_options,
        )
