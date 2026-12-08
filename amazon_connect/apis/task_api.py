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
from ..errors.create_task_template_error import CreateTaskTemplateErrorBody, create_task_template_error_mapper
from ..errors.delete_task_template_error import DeleteTaskTemplateErrorBody, delete_task_template_error_mapper
from ..errors.get_task_template_error import GetTaskTemplateErrorBody, get_task_template_error_mapper
from ..errors.list_task_templates_error import ListTaskTemplatesErrorBody, list_task_templates_error_mapper
from ..errors.update_task_template_error import UpdateTaskTemplateErrorBody, update_task_template_error_mapper
from ..models.create_task_template_response import CreateTaskTemplateResponse
from ..models.enums.status_list_task_templates import StatusListTaskTemplatesOrStr
from ..models.get_task_template_response import GetTaskTemplateResponse
from ..models.instance_task_template_request import InstanceTaskTemplateRequest, InstanceTaskTemplateRequestDict
from ..models.instance_task_template_request_update_task_template import (
    InstanceTaskTemplateRequestUpdateTaskTemplate,
    InstanceTaskTemplateRequestUpdateTaskTemplateDict,
)
from ..models.list_task_templates_response import ListTaskTemplatesResponse
from ..models.update_task_template_response import UpdateTaskTemplateResponse
from ..server.server import Server


class TaskApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TaskApiWithRawResponse(client, server, auth)

    def create_task_template(
        self,
        instance_id: str,
        *,
        body: InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTaskTemplateResponse:
        """Creates a new task template in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; PropertyValidationException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_task_template(instance_id, body=body, request_options=request_options)
        )

    def delete_task_template(
        self, instance_id: str, task_template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the task template.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_task_template(instance_id, task_template_id, request_options=request_options)
        )

    def get_task_template(
        self,
        instance_id: str,
        task_template_id: str,
        *,
        snapshot_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetTaskTemplateResponse:
        """Gets details about a specific task template in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            snapshot_version: The system generated version of a task template that is associated with a task, when the
                task is created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.get_task_template(
                instance_id, task_template_id, snapshot_version=snapshot_version, request_options=request_options
            ),
        )

    def list_task_templates(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListTaskTemplatesOrStr | None = None,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTaskTemplatesResponse:
        """Lists task templates for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. It is not expected that you set this because the value
                returned in the previous response is always null.
            max_results: The maximum number of results to return per page. It is not expected that you set this.
            status: Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from
                ACTIVE templates. If a template is marked as INACTIVE, then a task that refers to this template cannot
                be created.
            name: The name of the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_task_templates(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                status=status,
                name=name,
                request_options=request_options,
            ),
        )

    def update_task_template(
        self,
        task_template_id: str,
        instance_id: str,
        *,
        body: (
            InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateTaskTemplateResponse:
        """Updates details about a specific task template in the specified Connect Customer instance. This operation
        does not support partial updates. Instead it does a full update of template content.

        Args:
            task_template_id: A unique identifier for the task template.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; PropertyValidationException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_task_template(
                task_template_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TaskApiWithRawResponse:
        return self._with_raw_response


class AsyncTaskApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTaskApiWithRawResponse(client, server, auth)

    async def create_task_template(
        self,
        instance_id: str,
        *,
        body: InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTaskTemplateResponse:
        """Creates a new task template in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; PropertyValidationException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_task_template(instance_id, body=body, request_options=request_options)
        )

    async def delete_task_template(
        self, instance_id: str, task_template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the task template.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_task_template(
                instance_id, task_template_id, request_options=request_options
            ),
        )

    async def get_task_template(
        self,
        instance_id: str,
        task_template_id: str,
        *,
        snapshot_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetTaskTemplateResponse:
        """Gets details about a specific task template in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            snapshot_version: The system generated version of a task template that is associated with a task, when the
                task is created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_task_template(
                instance_id, task_template_id, snapshot_version=snapshot_version, request_options=request_options
            ),
        )

    async def list_task_templates(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListTaskTemplatesOrStr | None = None,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTaskTemplatesResponse:
        """Lists task templates for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. It is not expected that you set this because the value
                returned in the previous response is always null.
            max_results: The maximum number of results to return per page. It is not expected that you set this.
            status: Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from
                ACTIVE templates. If a template is marked as INACTIVE, then a task that refers to this template cannot
                be created.
            name: The name of the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_task_templates(
                instance_id,
                next_token=next_token,
                max_results=max_results,
                status=status,
                name=name,
                request_options=request_options,
            ),
        )

    async def update_task_template(
        self,
        task_template_id: str,
        instance_id: str,
        *,
        body: (
            InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateTaskTemplateResponse:
        """Updates details about a specific task template in the specified Connect Customer instance. This operation
        does not support partial updates. Instead it does a full update of template content.

        Args:
            task_template_id: A unique identifier for the task template.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; PropertyValidationException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_task_template(
                task_template_id, instance_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTaskApiWithRawResponse:
        return self._with_raw_response


class TaskApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_task_template(
        self,
        instance_id: str,
        *,
        body: InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTaskTemplateResponse, CreateTaskTemplateErrorBody]:
        """Creates a new task template in the specified Connect Customer instance.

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
            url_template=self._server.default("/instance/{InstanceId}/task/template"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTaskTemplateResponse],
            error_mapper=create_task_template_error_mapper,
            request_options=request_options,
        )

    def delete_task_template(
        self, instance_id: str, task_template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTaskTemplateErrorBody]:
        """Deletes the task template.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/instance/{InstanceId}/task/template/{TaskTemplateId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TaskTemplateId", task_template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_task_template_error_mapper,
            request_options=request_options,
        )

    def get_task_template(
        self,
        instance_id: str,
        task_template_id: str,
        *,
        snapshot_version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaskTemplateResponse, GetTaskTemplateErrorBody]:
        """Gets details about a specific task template in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            snapshot_version: The system generated version of a task template that is associated with a task, when the
                task is created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/task/template/{TaskTemplateId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TaskTemplateId", task_template_id)],
            query_params=[param[str | None]("snapshotVersion", snapshot_version)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTaskTemplateResponse],
            error_mapper=get_task_template_error_mapper,
            request_options=request_options,
        )

    def list_task_templates(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListTaskTemplatesOrStr | None = None,
        name: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTaskTemplatesResponse, ListTaskTemplatesErrorBody]:
        """Lists task templates for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. It is not expected that you set this because the value
                returned in the previous response is always null.
            max_results: The maximum number of results to return per page. It is not expected that you set this.
            status: Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from
                ACTIVE templates. If a template is marked as INACTIVE, then a task that refers to this template cannot
                be created.
            name: The name of the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/task/template"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[StatusListTaskTemplatesOrStr | None]("status", status),
                param[str | None]("name", name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTaskTemplatesResponse],
            error_mapper=list_task_templates_error_mapper,
            request_options=request_options,
        )

    def update_task_template(
        self,
        task_template_id: str,
        instance_id: str,
        *,
        body: (
            InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateTaskTemplateResponse, UpdateTaskTemplateErrorBody]:
        """Updates details about a specific task template in the specified Connect Customer instance. This operation
        does not support partial updates. Instead it does a full update of template content.

        Args:
            task_template_id: A unique identifier for the task template.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/instance/{InstanceId}/task/template/{TaskTemplateId}"),
            path_params=[param[str]("TaskTemplateId", task_template_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateTaskTemplateResponse],
            error_mapper=update_task_template_error_mapper,
            request_options=request_options,
        )


class AsyncTaskApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_task_template(
        self,
        instance_id: str,
        *,
        body: InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTaskTemplateResponse, CreateTaskTemplateErrorBody]:
        """Creates a new task template in the specified Connect Customer instance.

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
            url_template=self._server.default("/instance/{InstanceId}/task/template"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceTaskTemplateRequest | InstanceTaskTemplateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTaskTemplateResponse],
            error_mapper=create_task_template_error_mapper,
            request_options=request_options,
        )

    async def delete_task_template(
        self, instance_id: str, task_template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTaskTemplateErrorBody]:
        """Deletes the task template.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/instance/{InstanceId}/task/template/{TaskTemplateId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TaskTemplateId", task_template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_task_template_error_mapper,
            request_options=request_options,
        )

    async def get_task_template(
        self,
        instance_id: str,
        task_template_id: str,
        *,
        snapshot_version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetTaskTemplateResponse, GetTaskTemplateErrorBody]:
        """Gets details about a specific task template in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            task_template_id: A unique identifier for the task template.
            snapshot_version: The system generated version of a task template that is associated with a task, when the
                task is created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/task/template/{TaskTemplateId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TaskTemplateId", task_template_id)],
            query_params=[param[str | None]("snapshotVersion", snapshot_version)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTaskTemplateResponse],
            error_mapper=get_task_template_error_mapper,
            request_options=request_options,
        )

    async def list_task_templates(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        status: StatusListTaskTemplatesOrStr | None = None,
        name: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTaskTemplatesResponse, ListTaskTemplatesErrorBody]:
        """Lists task templates for the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results. It is not expected that you set this because the value
                returned in the previous response is always null.
            max_results: The maximum number of results to return per page. It is not expected that you set this.
            status: Marks a template as ACTIVE or INACTIVE for a task to refer to it. Tasks can only be created from
                ACTIVE templates. If a template is marked as INACTIVE, then a task that refers to this template cannot
                be created.
            name: The name of the task template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/task/template"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[StatusListTaskTemplatesOrStr | None]("status", status),
                param[str | None]("name", name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTaskTemplatesResponse],
            error_mapper=list_task_templates_error_mapper,
            request_options=request_options,
        )

    async def update_task_template(
        self,
        task_template_id: str,
        instance_id: str,
        *,
        body: (
            InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateTaskTemplateResponse, UpdateTaskTemplateErrorBody]:
        """Updates details about a specific task template in the specified Connect Customer instance. This operation
        does not support partial updates. Instead it does a full update of template content.

        Args:
            task_template_id: A unique identifier for the task template.
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/instance/{InstanceId}/task/template/{TaskTemplateId}"),
            path_params=[param[str]("TaskTemplateId", task_template_id), param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                InstanceTaskTemplateRequestUpdateTaskTemplate | InstanceTaskTemplateRequestUpdateTaskTemplateDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateTaskTemplateResponse],
            error_mapper=update_task_template_error_mapper,
            request_options=request_options,
        )
