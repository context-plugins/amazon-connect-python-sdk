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
from ..errors.create_prompt_error import CreatePromptErrorBody, create_prompt_error_mapper
from ..errors.delete_prompt_error import DeletePromptErrorBody, delete_prompt_error_mapper
from ..errors.describe_prompt_error import DescribePromptErrorBody, describe_prompt_error_mapper
from ..errors.update_prompt_error import UpdatePromptErrorBody, update_prompt_error_mapper
from ..models.create_prompt_response import CreatePromptResponse
from ..models.describe_prompt_response import DescribePromptResponse
from ..models.prompts_request import PromptsRequest, PromptsRequestDict
from ..models.prompts_request_update_prompt import PromptsRequestUpdatePrompt, PromptsRequestUpdatePromptDict
from ..models.update_prompt_response import UpdatePromptResponse
from ..server.server import Server


class Prompts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PromptsWithRawResponse(client, server, auth)

    def create_prompt(
        self,
        instance_id: str,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreatePromptResponse:
        """Creates a prompt. For more information about prompts, such as supported file types and maximum length, see
        Create prompts in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ``error`` is
                ``InvalidParameterException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_prompt(instance_id, body=body, request_options=request_options))

    def delete_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.delete_prompt(instance_id, prompt_id, request_options=request_options))

    def describe_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribePromptResponse:
        """Describes the prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.describe_prompt(instance_id, prompt_id, request_options=request_options))

    def update_prompt(
        self,
        instance_id: str,
        prompt_id: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdatePromptResponse:
        """Updates a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_prompt(instance_id, prompt_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PromptsWithRawResponse:
        return self._with_raw_response


class AsyncPrompts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPromptsWithRawResponse(client, server, auth)

    async def create_prompt(
        self,
        instance_id: str,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreatePromptResponse:
        """Creates a prompt. For more information about prompts, such as supported file types and maximum length, see
        Create prompts in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException LimitExceededException; ThrottlingException ``error`` is
                ``InvalidParameterException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_prompt(instance_id, body=body, request_options=request_options)
        )

    async def delete_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_prompt(instance_id, prompt_id, request_options=request_options)
        )

    async def describe_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribePromptResponse:
        """Describes the prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_prompt(instance_id, prompt_id, request_options=request_options)
        )

    async def update_prompt(
        self,
        instance_id: str,
        prompt_id: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdatePromptResponse:
        """Updates a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_prompt(
                instance_id, prompt_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPromptsWithRawResponse:
        return self._with_raw_response


class PromptsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_prompt(
        self,
        instance_id: str,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptResponse, CreatePromptErrorBody]:
        """Creates a prompt. For more information about prompts, such as supported file types and maximum length, see
        Create prompts in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/prompts/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequest | PromptsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreatePromptResponse],
            error_mapper=create_prompt_error_mapper,
            request_options=request_options,
        )

    def delete_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePromptErrorBody]:
        """Deletes a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/prompts/{InstanceId}/{PromptId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("PromptId", prompt_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_prompt_error_mapper,
            request_options=request_options,
        )

    def describe_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePromptResponse, DescribePromptErrorBody]:
        """Describes the prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prompts/{InstanceId}/{PromptId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("PromptId", prompt_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribePromptResponse],
            error_mapper=describe_prompt_error_mapper,
            request_options=request_options,
        )

    def update_prompt(
        self,
        instance_id: str,
        prompt_id: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePromptResponse, UpdatePromptErrorBody]:
        """Updates a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/prompts/{InstanceId}/{PromptId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("PromptId", prompt_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdatePromptResponse],
            error_mapper=update_prompt_error_mapper,
            request_options=request_options,
        )


class AsyncPromptsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_prompt(
        self,
        instance_id: str,
        *,
        body: PromptsRequest | PromptsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreatePromptResponse, CreatePromptErrorBody]:
        """Creates a prompt. For more information about prompts, such as supported file types and maximum length, see
        Create prompts in the Connect Customer Administrator Guide.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/prompts/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequest | PromptsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreatePromptResponse],
            error_mapper=create_prompt_error_mapper,
            request_options=request_options,
        )

    async def delete_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeletePromptErrorBody]:
        """Deletes a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/prompts/{InstanceId}/{PromptId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("PromptId", prompt_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_prompt_error_mapper,
            request_options=request_options,
        )

    async def describe_prompt(
        self, instance_id: str, prompt_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribePromptResponse, DescribePromptErrorBody]:
        """Describes the prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/prompts/{InstanceId}/{PromptId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("PromptId", prompt_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribePromptResponse],
            error_mapper=describe_prompt_error_mapper,
            request_options=request_options,
        )

    async def update_prompt(
        self,
        instance_id: str,
        prompt_id: str,
        *,
        body: PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdatePromptResponse, UpdatePromptErrorBody]:
        """Updates a prompt.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            prompt_id: A unique identifier for the prompt.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/prompts/{InstanceId}/{PromptId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("PromptId", prompt_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PromptsRequestUpdatePrompt | PromptsRequestUpdatePromptDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdatePromptResponse],
            error_mapper=update_prompt_error_mapper,
            request_options=request_options,
        )
