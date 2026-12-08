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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_test_case_error import CreateTestCaseErrorBody, create_test_case_error_mapper
from ..errors.delete_test_case_error import DeleteTestCaseErrorBody, delete_test_case_error_mapper
from ..errors.describe_test_case_error import DescribeTestCaseErrorBody, describe_test_case_error_mapper
from ..errors.update_test_case_error import UpdateTestCaseErrorBody, update_test_case_error_mapper
from ..models.create_test_case_response import CreateTestCaseResponse
from ..models.describe_test_case_response import DescribeTestCaseResponse
from ..models.enums.status_describe_test_case import StatusDescribeTestCaseOrStr
from ..models.test_cases_request import TestCasesRequest, TestCasesRequestDict
from ..models.test_cases_request_update_test_case import (
    TestCasesRequestUpdateTestCase,
    TestCasesRequestUpdateTestCaseDict,
)
from ..server.server import Server


class TestCases:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TestCasesWithRawResponse(client, server, auth)

    def create_test_case(
        self,
        instance_id: str,
        *,
        x_amz_resource_id: str | None = None,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequest | TestCasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTestCaseResponse:
        """Creates a test case with its content and metadata for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            x_amz_resource_id: Id of the test case if you want to create it in a replica region using Amazon Connect
                Global Resiliency
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; IdempotencyException InternalServiceException
                InvalidParameterException; InvalidRequestException; InvalidTestCaseException LimitExceededException;
                ThrottlingException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_test_case(
                instance_id,
                x_amz_resource_id=x_amz_resource_id,
                x_amz_last_modified_time=x_amz_last_modified_time,
                x_amz_last_modified_region=x_amz_last_modified_region,
                body=body,
                request_options=request_options,
            ),
        )

    def delete_test_case(
        self, instance_id: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the test case that has already been created for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_test_case(instance_id, test_case_id, request_options=request_options)
        )

    def describe_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        status: StatusDescribeTestCaseOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeTestCaseResponse:
        """Describes the specified test case and allows you to get the content and metadata of the test case for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case.
            status: The status of the test case version to retrieve. If not specified, returns the published version if
                available, otherwise returns the saved version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.describe_test_case(
                instance_id, test_case_id, status=status, request_options=request_options
            ),
        )

    def update_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates any of the metadata for a test case, such as the name, description, and status or content of an
        existing test case. This API doesn't allow customers to update the tags of the test case resource for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to update.
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException; InvalidTestCaseException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.update_test_case(
                instance_id,
                test_case_id,
                x_amz_last_modified_time=x_amz_last_modified_time,
                x_amz_last_modified_region=x_amz_last_modified_region,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> TestCasesWithRawResponse:
        return self._with_raw_response


class AsyncTestCases:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTestCasesWithRawResponse(client, server, auth)

    async def create_test_case(
        self,
        instance_id: str,
        *,
        x_amz_resource_id: str | None = None,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequest | TestCasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTestCaseResponse:
        """Creates a test case with its content and metadata for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            x_amz_resource_id: Id of the test case if you want to create it in a replica region using Amazon Connect
                Global Resiliency
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; IdempotencyException InternalServiceException
                InvalidParameterException; InvalidRequestException; InvalidTestCaseException LimitExceededException;
                ThrottlingException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_test_case(
                instance_id,
                x_amz_resource_id=x_amz_resource_id,
                x_amz_last_modified_time=x_amz_last_modified_time,
                x_amz_last_modified_region=x_amz_last_modified_region,
                body=body,
                request_options=request_options,
            ),
        )

    async def delete_test_case(
        self, instance_id: str, test_case_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the test case that has already been created for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_test_case(instance_id, test_case_id, request_options=request_options)
        )

    async def describe_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        status: StatusDescribeTestCaseOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeTestCaseResponse:
        """Describes the specified test case and allows you to get the content and metadata of the test case for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case.
            status: The status of the test case version to retrieve. If not specified, returns the published version if
                available, otherwise returns the saved version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.describe_test_case(
                instance_id, test_case_id, status=status, request_options=request_options
            ),
        )

    async def update_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates any of the metadata for a test case, such as the name, description, and status or content of an
        existing test case. This API doesn't allow customers to update the tags of the test case resource for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to update.
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException; InvalidTestCaseException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.update_test_case(
                instance_id,
                test_case_id,
                x_amz_last_modified_time=x_amz_last_modified_time,
                x_amz_last_modified_region=x_amz_last_modified_region,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTestCasesWithRawResponse:
        return self._with_raw_response


class TestCasesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_test_case(
        self,
        instance_id: str,
        *,
        x_amz_resource_id: str | None = None,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequest | TestCasesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTestCaseResponse, CreateTestCaseErrorBody]:
        """Creates a test case with its content and metadata for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            x_amz_resource_id: Id of the test case if you want to create it in a replica region using Amazon Connect
                Global Resiliency
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/test-cases/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[
                param[str | None]("x-amz-resource-id", x_amz_resource_id),
                param[RFC3339DateTime | None]("x-amz-last-modified-time", x_amz_last_modified_time),
                param[str | None]("x-amz-last-modified-region", x_amz_last_modified_region),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TestCasesRequest | TestCasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTestCaseResponse],
            error_mapper=create_test_case_error_mapper,
            request_options=request_options,
        )

    def delete_test_case(
        self, instance_id: str, test_case_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTestCaseErrorBody]:
        """Deletes the test case that has already been created for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/test-cases/{InstanceId}/{TestCaseId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TestCaseId", test_case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_test_case_error_mapper,
            request_options=request_options,
        )

    def describe_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        status: StatusDescribeTestCaseOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeTestCaseResponse, DescribeTestCaseErrorBody]:
        """Describes the specified test case and allows you to get the content and metadata of the test case for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case.
            status: The status of the test case version to retrieve. If not specified, returns the published version if
                available, otherwise returns the saved version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/test-cases/{InstanceId}/{TestCaseId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TestCaseId", test_case_id)],
            query_params=[param[StatusDescribeTestCaseOrStr | None]("status", status)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeTestCaseResponse],
            error_mapper=describe_test_case_error_mapper,
            request_options=request_options,
        )

    def update_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTestCaseErrorBody]:
        """Updates any of the metadata for a test case, such as the name, description, and status or content of an
        existing test case. This API doesn't allow customers to update the tags of the test case resource for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to update.
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/test-cases/{InstanceId}/{TestCaseId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TestCaseId", test_case_id)],
            headers=[
                param[RFC3339DateTime | None]("x-amz-last-modified-time", x_amz_last_modified_time),
                param[str | None]("x-amz-last-modified-region", x_amz_last_modified_region),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_test_case_error_mapper,
            request_options=request_options,
        )


class AsyncTestCasesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_test_case(
        self,
        instance_id: str,
        *,
        x_amz_resource_id: str | None = None,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequest | TestCasesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTestCaseResponse, CreateTestCaseErrorBody]:
        """Creates a test case with its content and metadata for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            x_amz_resource_id: Id of the test case if you want to create it in a replica region using Amazon Connect
                Global Resiliency
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/test-cases/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[
                param[str | None]("x-amz-resource-id", x_amz_resource_id),
                param[RFC3339DateTime | None]("x-amz-last-modified-time", x_amz_last_modified_time),
                param[str | None]("x-amz-last-modified-region", x_amz_last_modified_region),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TestCasesRequest | TestCasesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTestCaseResponse],
            error_mapper=create_test_case_error_mapper,
            request_options=request_options,
        )

    async def delete_test_case(
        self, instance_id: str, test_case_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTestCaseErrorBody]:
        """Deletes the test case that has already been created for the specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/test-cases/{InstanceId}/{TestCaseId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TestCaseId", test_case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_test_case_error_mapper,
            request_options=request_options,
        )

    async def describe_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        status: StatusDescribeTestCaseOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeTestCaseResponse, DescribeTestCaseErrorBody]:
        """Describes the specified test case and allows you to get the content and metadata of the test case for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case.
            status: The status of the test case version to retrieve. If not specified, returns the published version if
                available, otherwise returns the saved version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/test-cases/{InstanceId}/{TestCaseId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TestCaseId", test_case_id)],
            query_params=[param[StatusDescribeTestCaseOrStr | None]("status", status)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeTestCaseResponse],
            error_mapper=describe_test_case_error_mapper,
            request_options=request_options,
        )

    async def update_test_case(
        self,
        instance_id: str,
        test_case_id: str,
        *,
        x_amz_last_modified_time: RFC3339DateTime | None = None,
        x_amz_last_modified_region: str | None = None,
        body: TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTestCaseErrorBody]:
        """Updates any of the metadata for a test case, such as the name, description, and status or content of an
        existing test case. This API doesn't allow customers to update the tags of the test case resource for the
        specified Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance.
            test_case_id: The identifier of the test case to update.
            x_amz_last_modified_time: The time at which the resource was last modified.
            x_amz_last_modified_region: The region in which the resource was last modified
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/test-cases/{InstanceId}/{TestCaseId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("TestCaseId", test_case_id)],
            headers=[
                param[RFC3339DateTime | None]("x-amz-last-modified-time", x_amz_last_modified_time),
                param[str | None]("x-amz-last-modified-region", x_amz_last_modified_region),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[TestCasesRequestUpdateTestCase | TestCasesRequestUpdateTestCaseDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_test_case_error_mapper,
            request_options=request_options,
        )
