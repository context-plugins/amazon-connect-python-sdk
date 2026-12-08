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
from ..errors.create_extraction_definition_error import (
    CreateExtractionDefinitionErrorBody,
    create_extraction_definition_error_mapper,
)
from ..errors.delete_extraction_definition_error import (
    DeleteExtractionDefinitionErrorBody,
    delete_extraction_definition_error_mapper,
)
from ..errors.describe_extraction_definition_error import (
    DescribeExtractionDefinitionErrorBody,
    describe_extraction_definition_error_mapper,
)
from ..errors.list_extraction_definitions_error import (
    ListExtractionDefinitionsErrorBody,
    list_extraction_definitions_error_mapper,
)
from ..errors.update_extraction_definition_error import (
    UpdateExtractionDefinitionErrorBody,
    update_extraction_definition_error_mapper,
)
from ..models.create_extraction_definition_response import CreateExtractionDefinitionResponse
from ..models.describe_extraction_definition_response import DescribeExtractionDefinitionResponse
from ..models.extraction_definitions_request import ExtractionDefinitionsRequest, ExtractionDefinitionsRequestDict
from ..models.extraction_definitions_request_update_extraction_definition import (
    ExtractionDefinitionsRequestUpdateExtractionDefinition,
    ExtractionDefinitionsRequestUpdateExtractionDefinitionDict,
)
from ..models.list_extraction_definitions_response import ListExtractionDefinitionsResponse
from ..server.server import Server


class ExtractionDefinitions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExtractionDefinitionsWithRawResponse(client, server, auth)

    def create_extraction_definition(
        self,
        instance_id: str,
        *,
        body: ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateExtractionDefinitionResponse:
        """Creates an extraction definition in the specified Connect Customer instance. An extraction definition
        specifies how structured data is extracted from customer interactions using generative AI, including the prompt
        hint that guides extraction and the behavior when a value cannot be found.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_extraction_definition(
                instance_id, body=body, request_options=request_options
            ),
        )

    def delete_extraction_definition(
        self, instance_id: str, extraction_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an extraction definition from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_extraction_definition(
                instance_id, extraction_definition_id, request_options=request_options
            ),
        )

    def describe_extraction_definition(
        self, instance_id: str, extraction_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeExtractionDefinitionResponse:
        """Describes an extraction definition in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_extraction_definition(
                instance_id, extraction_definition_id, request_options=request_options
            ),
        )

    def list_extraction_definitions(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExtractionDefinitionsResponse:
        """Lists extraction definitions in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_extraction_definitions(
                instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def update_extraction_definition(
        self,
        extraction_definition_id: str,
        instance_id: str,
        *,
        body: (
            ExtractionDefinitionsRequestUpdateExtractionDefinition
            | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates an extraction definition in the specified Connect Customer instance.

        Args:
            extraction_definition_id: The identifier of the extraction definition to update.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_extraction_definition(
                extraction_definition_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ExtractionDefinitionsWithRawResponse:
        return self._with_raw_response


class AsyncExtractionDefinitions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExtractionDefinitionsWithRawResponse(client, server, auth)

    async def create_extraction_definition(
        self,
        instance_id: str,
        *,
        body: ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateExtractionDefinitionResponse:
        """Creates an extraction definition in the specified Connect Customer instance. An extraction definition
        specifies how structured data is extracted from customer interactions using generative AI, including the prompt
        hint that guides extraction and the behavior when a value cannot be found.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidRequestException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ResourceConflictException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_extraction_definition(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_extraction_definition(
        self,
        instance_id: str,
        extraction_definition_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an extraction definition from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_extraction_definition(
                instance_id, extraction_definition_id, request_options=request_options
            ),
        )

    async def describe_extraction_definition(
        self,
        instance_id: str,
        extraction_definition_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeExtractionDefinitionResponse:
        """Describes an extraction definition in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_extraction_definition(
                instance_id, extraction_definition_id, request_options=request_options
            ),
        )

    async def list_extraction_definitions(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExtractionDefinitionsResponse:
        """Lists extraction definitions in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_extraction_definitions(
                instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def update_extraction_definition(
        self,
        extraction_definition_id: str,
        instance_id: str,
        *,
        body: (
            ExtractionDefinitionsRequestUpdateExtractionDefinition
            | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates an extraction definition in the specified Connect Customer instance.

        Args:
            extraction_definition_id: The identifier of the extraction definition to update.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                AccessDeniedException | ResourceNotFoundException | ResourceConflictException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_extraction_definition(
                extraction_definition_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncExtractionDefinitionsWithRawResponse:
        return self._with_raw_response


class ExtractionDefinitionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_extraction_definition(
        self,
        instance_id: str,
        *,
        body: ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateExtractionDefinitionResponse, CreateExtractionDefinitionErrorBody]:
        """Creates an extraction definition in the specified Connect Customer instance. An extraction definition
        specifies how structured data is extracted from customer interactions using generative AI, including the prompt
        hint that guides extraction and the behavior when a value cannot be found.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/extraction-definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateExtractionDefinitionResponse],
            error_mapper=create_extraction_definition_error_mapper,
            request_options=request_options,
        )

    def delete_extraction_definition(
        self, instance_id: str, extraction_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteExtractionDefinitionErrorBody]:
        """Deletes an extraction definition from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/extraction-definitions/{InstanceId}/{ExtractionDefinitionId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ExtractionDefinitionId", extraction_definition_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_extraction_definition_error_mapper,
            request_options=request_options,
        )

    def describe_extraction_definition(
        self, instance_id: str, extraction_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeExtractionDefinitionResponse, DescribeExtractionDefinitionErrorBody]:
        """Describes an extraction definition in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/extraction-definitions/{InstanceId}/{ExtractionDefinitionId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ExtractionDefinitionId", extraction_definition_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeExtractionDefinitionResponse],
            error_mapper=describe_extraction_definition_error_mapper,
            request_options=request_options,
        )

    def list_extraction_definitions(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExtractionDefinitionsResponse, ListExtractionDefinitionsErrorBody]:
        """Lists extraction definitions in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/extraction-definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExtractionDefinitionsResponse],
            error_mapper=list_extraction_definitions_error_mapper,
            request_options=request_options,
        )

    def update_extraction_definition(
        self,
        extraction_definition_id: str,
        instance_id: str,
        *,
        body: (
            ExtractionDefinitionsRequestUpdateExtractionDefinition
            | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateExtractionDefinitionErrorBody]:
        """Updates an extraction definition in the specified Connect Customer instance.

        Args:
            extraction_definition_id: The identifier of the extraction definition to update.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/extraction-definitions/{InstanceId}/{ExtractionDefinitionId}"),
            path_params=[
                param[str]("ExtractionDefinitionId", extraction_definition_id),
                param[str]("InstanceId", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExtractionDefinitionsRequestUpdateExtractionDefinition
                    | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_extraction_definition_error_mapper,
            request_options=request_options,
        )


class AsyncExtractionDefinitionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_extraction_definition(
        self,
        instance_id: str,
        *,
        body: ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateExtractionDefinitionResponse, CreateExtractionDefinitionErrorBody]:
        """Creates an extraction definition in the specified Connect Customer instance. An extraction definition
        specifies how structured data is extracted from customer interactions using generative AI, including the prompt
        hint that guides extraction and the behavior when a value cannot be found.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/extraction-definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExtractionDefinitionsRequest | ExtractionDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateExtractionDefinitionResponse],
            error_mapper=create_extraction_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_extraction_definition(
        self,
        instance_id: str,
        extraction_definition_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteExtractionDefinitionErrorBody]:
        """Deletes an extraction definition from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/extraction-definitions/{InstanceId}/{ExtractionDefinitionId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ExtractionDefinitionId", extraction_definition_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_extraction_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_extraction_definition(
        self,
        instance_id: str,
        extraction_definition_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeExtractionDefinitionResponse, DescribeExtractionDefinitionErrorBody]:
        """Describes an extraction definition in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            extraction_definition_id: The identifier of the extraction definition to describe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/extraction-definitions/{InstanceId}/{ExtractionDefinitionId}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ExtractionDefinitionId", extraction_definition_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeExtractionDefinitionResponse],
            error_mapper=describe_extraction_definition_error_mapper,
            request_options=request_options,
        )

    async def list_extraction_definitions(
        self,
        instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExtractionDefinitionsResponse, ListExtractionDefinitionsErrorBody]:
        """Lists extraction definitions in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            max_results: The maximum number of results to return per page. The default MaxResult size is 100.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/extraction-definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExtractionDefinitionsResponse],
            error_mapper=list_extraction_definitions_error_mapper,
            request_options=request_options,
        )

    async def update_extraction_definition(
        self,
        extraction_definition_id: str,
        instance_id: str,
        *,
        body: (
            ExtractionDefinitionsRequestUpdateExtractionDefinition
            | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateExtractionDefinitionErrorBody]:
        """Updates an extraction definition in the specified Connect Customer instance.

        Args:
            extraction_definition_id: The identifier of the extraction definition to update.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/extraction-definitions/{InstanceId}/{ExtractionDefinitionId}"),
            path_params=[
                param[str]("ExtractionDefinitionId", extraction_definition_id),
                param[str]("InstanceId", instance_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    ExtractionDefinitionsRequestUpdateExtractionDefinition
                    | ExtractionDefinitionsRequestUpdateExtractionDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_extraction_definition_error_mapper,
            request_options=request_options,
        )
