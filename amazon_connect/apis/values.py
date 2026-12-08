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
from ..errors.batch_create_data_table_value_error import (
    BatchCreateDataTableValueErrorBody,
    batch_create_data_table_value_error_mapper,
)
from ..errors.batch_delete_data_table_value_error import (
    BatchDeleteDataTableValueErrorBody,
    batch_delete_data_table_value_error_mapper,
)
from ..errors.batch_describe_data_table_value_error import (
    BatchDescribeDataTableValueErrorBody,
    batch_describe_data_table_value_error_mapper,
)
from ..errors.batch_update_data_table_value_error import (
    BatchUpdateDataTableValueErrorBody,
    batch_update_data_table_value_error_mapper,
)
from ..errors.evaluate_data_table_values_error import (
    EvaluateDataTableValuesErrorBody,
    evaluate_data_table_values_error_mapper,
)
from ..errors.list_data_table_primary_values_error import (
    ListDataTablePrimaryValuesErrorBody,
    list_data_table_primary_values_error_mapper,
)
from ..errors.list_data_table_values_error import ListDataTableValuesErrorBody, list_data_table_values_error_mapper
from ..errors.list_object_type_attribute_values_error import (
    ListObjectTypeAttributeValuesErrorBody,
    list_object_type_attribute_values_error_mapper,
)
from ..errors.list_profile_attribute_values_error import (
    ListProfileAttributeValuesErrorBody,
    list_profile_attribute_values_error_mapper,
)
from ..errors.update_data_table_primary_values_error import (
    UpdateDataTablePrimaryValuesErrorBody,
    update_data_table_primary_values_error_mapper,
)
from ..models.batch_create_data_table_value_response import BatchCreateDataTableValueResponse
from ..models.batch_delete_data_table_value_response import BatchDeleteDataTableValueResponse
from ..models.batch_describe_data_table_value_response import BatchDescribeDataTableValueResponse
from ..models.batch_update_data_table_value_response import BatchUpdateDataTableValueResponse
from ..models.data_tables_values_create_request import DataTablesValuesCreateRequest, DataTablesValuesCreateRequestDict
from ..models.data_tables_values_delete_request import DataTablesValuesDeleteRequest, DataTablesValuesDeleteRequestDict
from ..models.data_tables_values_describe_request import (
    DataTablesValuesDescribeRequest,
    DataTablesValuesDescribeRequestDict,
)
from ..models.data_tables_values_evaluate_request import (
    DataTablesValuesEvaluateRequest,
    DataTablesValuesEvaluateRequestDict,
)
from ..models.data_tables_values_list_primary_request import (
    DataTablesValuesListPrimaryRequest,
    DataTablesValuesListPrimaryRequestDict,
)
from ..models.data_tables_values_list_request import DataTablesValuesListRequest, DataTablesValuesListRequestDict
from ..models.data_tables_values_update_primary_request import (
    DataTablesValuesUpdatePrimaryRequest,
    DataTablesValuesUpdatePrimaryRequestDict,
)
from ..models.data_tables_values_update_request import DataTablesValuesUpdateRequest, DataTablesValuesUpdateRequestDict
from ..models.evaluate_data_table_values_response import EvaluateDataTableValuesResponse
from ..models.list_data_table_primary_values_response import ListDataTablePrimaryValuesResponse
from ..models.list_data_table_values_response import ListDataTableValuesResponse
from ..models.list_object_type_attribute_values_response import ListObjectTypeAttributeValuesResponse
from ..models.profile_attribute_values_response import ProfileAttributeValuesResponse
from ..models.update_data_table_primary_values_response import UpdateDataTablePrimaryValuesResponse
from ..server.server import Server


class Values:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ValuesWithRawResponse(client, server, auth)

    def batch_create_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchCreateDataTableValueResponse:
        """Creates values for attributes in a data table. The value may be a default or it may be associated with a
        primary value. The value must pass all customer defined validation as well as the default validation for the
        value type. The operation must conform to Batch Operation API Standards. Although the standard specifies that
        successful and failed entities are listed separately in the response, authorization fails if any primary values
        or attributes are unauthorized. The combination of primary values and the attribute name serve as the identifier
        for the individual item request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_create_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    def batch_delete_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDeleteDataTableValueResponse:
        """Deletes multiple values from a data table. API users may delete values at any time. When deletion is
        requested from the admin website, a warning is shown alerting the user of the most recent time the attribute and
        its values were accessed. System managed values are not deletable by customers.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_delete_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    def batch_describe_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDescribeDataTableValueResponse:
        """Retrieves multiple values from a data table without evaluating expressions. Returns the raw stored values
        along with metadata such as lock versions and modification timestamps. "Describe" is a deprecated term but is
        allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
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
            self._with_raw_response.batch_describe_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    def batch_update_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchUpdateDataTableValueResponse:
        """Updates multiple data table values using all properties from BatchCreateDataTableValue. System managed values
        are not modifiable by customers. The operation requires proper lock versions to prevent concurrent modification
        conflicts.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_update_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    def evaluate_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EvaluateDataTableValuesResponse:
        """Evaluates values at the time of the request and returns them. It considers the request's timezone or the
        table's timezone, in that order, when accessing time based tables. When a value is accessed, the accessor's
        identity and the time of access are saved alongside the value to help identify values that are actively in use.
        The term "Batch" is not included in the operation name since it does not meet all the criteria for a batch
        operation as specified in Batch Operations: Amazon Web Services API Standards.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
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
            self._with_raw_response.evaluate_data_table_values(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    def list_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataTablePrimaryValuesResponse:
        """Lists all primary value combinations for a given data table. Returns the unique combinations of primary
        attribute values that identify records in the table. Up to 100 records are returned per request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose primary values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table primary values to return in one page of results.
            body: The request body.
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
            self._with_raw_response.list_data_table_primary_values(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    def list_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListRequest | DataTablesValuesListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataTableValuesResponse:
        """Lists values stored in a data table with optional filtering by record IDs or primary attribute values.
        Returns the raw stored values along with metadata such as lock versions and modification timestamps.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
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
            self._with_raw_response.list_data_table_values(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    def list_object_type_attribute_values(
        self,
        domain_name: str,
        object_type_name: str,
        attribute_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListObjectTypeAttributeValuesResponse:
        """The ListObjectTypeAttributeValues API provides access to the most recent distinct values for any specified
        attribute, making it valuable for real-time data validation and consistency checks within your object types.
        This API works across domain, supporting both custom and standard object types. The API accepts the object type
        name, attribute name, and domain name as input parameters and returns values up to the storage limit of
        approximately 350KB.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            attribute_name: The attribute name.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page. Valid Range: Minimum value of 1. Maximum value
                of 100. If not provided default as 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_object_type_attribute_values(
                domain_name,
                object_type_name,
                attribute_name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_profile_attribute_values(
        self, domain_name: str, attribute_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileAttributeValuesResponse:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            attribute_name: The attribute name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_profile_attribute_values(
                domain_name, attribute_name, request_options=request_options
            ),
        )

    def update_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDataTablePrimaryValuesResponse:
        """Updates the primary values for a record. This operation affects all existing values that are currently
        associated to the record and its primary values. Users that have restrictions on attributes and/or primary
        values are not authorized to use this endpoint. The combination of new primary values must be unique within the
        table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_table_primary_values(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ValuesWithRawResponse:
        return self._with_raw_response


class AsyncValues:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncValuesWithRawResponse(client, server, auth)

    async def batch_create_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchCreateDataTableValueResponse:
        """Creates values for attributes in a data table. The value may be a default or it may be associated with a
        primary value. The value must pass all customer defined validation as well as the default validation for the
        value type. The operation must conform to Batch Operation API Standards. Although the standard specifies that
        successful and failed entities are listed separately in the response, authorization fails if any primary values
        or attributes are unauthorized. The combination of primary values and the attribute name serve as the identifier
        for the individual item request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException; DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_create_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    async def batch_delete_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDeleteDataTableValueResponse:
        """Deletes multiple values from a data table. API users may delete values at any time. When deletion is
        requested from the admin website, a warning is shown alerting the user of the most recent time the attribute and
        its values were accessed. System managed values are not deletable by customers.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_delete_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    async def batch_describe_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDescribeDataTableValueResponse:
        """Retrieves multiple values from a data table without evaluating expressions. Returns the raw stored values
        along with metadata such as lock versions and modification timestamps. "Describe" is a deprecated term but is
        allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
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
            await self._with_raw_response.batch_describe_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    async def batch_update_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchUpdateDataTableValueResponse:
        """Updates multiple data table values using all properties from BatchCreateDataTableValue. System managed values
        are not modifiable by customers. The operation requires proper lock versions to prevent concurrent modification
        conflicts.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_update_data_table_value(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    async def evaluate_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EvaluateDataTableValuesResponse:
        """Evaluates values at the time of the request and returns them. It considers the request's timezone or the
        table's timezone, in that order, when accessing time based tables. When a value is accessed, the accessor's
        identity and the time of access are saved alongside the value to help identify values that are actively in use.
        The term "Batch" is not included in the operation name since it does not meet all the criteria for a batch
        operation as specified in Batch Operations: Amazon Web Services API Standards.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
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
            await self._with_raw_response.evaluate_data_table_values(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataTablePrimaryValuesResponse:
        """Lists all primary value combinations for a given data table. Returns the unique combinations of primary
        attribute values that identify records in the table. Up to 100 records are returned per request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose primary values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table primary values to return in one page of results.
            body: The request body.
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
            await self._with_raw_response.list_data_table_primary_values(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListRequest | DataTablesValuesListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataTableValuesResponse:
        """Lists values stored in a data table with optional filtering by record IDs or primary attribute values.
        Returns the raw stored values along with metadata such as lock versions and modification timestamps.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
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
            await self._with_raw_response.list_data_table_values(
                instance_id,
                data_table_id,
                next_token=next_token,
                max_results=max_results,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_object_type_attribute_values(
        self,
        domain_name: str,
        object_type_name: str,
        attribute_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListObjectTypeAttributeValuesResponse:
        """The ListObjectTypeAttributeValues API provides access to the most recent distinct values for any specified
        attribute, making it valuable for real-time data validation and consistency checks within your object types.
        This API works across domain, supporting both custom and standard object types. The API accepts the object type
        name, attribute name, and domain name as input parameters and returns values up to the storage limit of
        approximately 350KB.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            attribute_name: The attribute name.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page. Valid Range: Minimum value of 1. Maximum value
                of 100. If not provided default as 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_object_type_attribute_values(
                domain_name,
                object_type_name,
                attribute_name,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_profile_attribute_values(
        self, domain_name: str, attribute_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileAttributeValuesResponse:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            attribute_name: The attribute name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_profile_attribute_values(
                domain_name, attribute_name, request_options=request_options
            ),
        )

    async def update_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDataTablePrimaryValuesResponse:
        """Updates the primary values for a record. This operation affects all existing values that are currently
        associated to the record and its primary values. Users that have restrictions on attributes and/or primary
        values are not authorized to use this endpoint. The combination of new primary values must be unique within the
        table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_table_primary_values(
                instance_id, data_table_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncValuesWithRawResponse:
        return self._with_raw_response


class ValuesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_create_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateDataTableValueResponse, BatchCreateDataTableValueErrorBody]:
        """Creates values for attributes in a data table. The value may be a default or it may be associated with a
        primary value. The value must pass all customer defined validation as well as the default validation for the
        value type. The operation must conform to Batch Operation API Standards. Although the standard specifies that
        successful and failed entities are listed separately in the response, authorization fails if any primary values
        or attributes are unauthorized. The combination of primary values and the attribute name serve as the identifier
        for the individual item request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/create"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchCreateDataTableValueResponse],
            error_mapper=batch_create_data_table_value_error_mapper,
            request_options=request_options,
        )

    def batch_delete_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteDataTableValueResponse, BatchDeleteDataTableValueErrorBody]:
        """Deletes multiple values from a data table. API users may delete values at any time. When deletion is
        requested from the admin website, a warning is shown alerting the user of the most recent time the attribute and
        its values were accessed. System managed values are not deletable by customers.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/delete"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDeleteDataTableValueResponse],
            error_mapper=batch_delete_data_table_value_error_mapper,
            request_options=request_options,
        )

    def batch_describe_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDescribeDataTableValueResponse, BatchDescribeDataTableValueErrorBody]:
        """Retrieves multiple values from a data table without evaluating expressions. Returns the raw stored values
        along with metadata such as lock versions and modification timestamps. "Describe" is a deprecated term but is
        allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/describe"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDescribeDataTableValueResponse],
            error_mapper=batch_describe_data_table_value_error_mapper,
            request_options=request_options,
        )

    def batch_update_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateDataTableValueResponse, BatchUpdateDataTableValueErrorBody]:
        """Updates multiple data table values using all properties from BatchCreateDataTableValue. System managed values
        are not modifiable by customers. The operation requires proper lock versions to prevent concurrent modification
        conflicts.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/update"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchUpdateDataTableValueResponse],
            error_mapper=batch_update_data_table_value_error_mapper,
            request_options=request_options,
        )

    def evaluate_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EvaluateDataTableValuesResponse, EvaluateDataTableValuesErrorBody]:
        """Evaluates values at the time of the request and returns them. It considers the request's timezone or the
        table's timezone, in that order, when accessing time based tables. When a value is accessed, the accessor's
        identity and the time of access are saved alongside the value to help identify values that are actively in use.
        The term "Batch" is not included in the operation name since it does not meet all the criteria for a batch
        operation as specified in Batch Operations: Amazon Web Services API Standards.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/evaluate"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[EvaluateDataTableValuesResponse],
            error_mapper=evaluate_data_table_values_error_mapper,
            request_options=request_options,
        )

    def list_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTablePrimaryValuesResponse, ListDataTablePrimaryValuesErrorBody]:
        """Lists all primary value combinations for a given data table. Returns the unique combinations of primary
        attribute values that identify records in the table. Up to 100 records are returned per request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose primary values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table primary values to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/list-primary"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataTablePrimaryValuesResponse],
            error_mapper=list_data_table_primary_values_error_mapper,
            request_options=request_options,
        )

    def list_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListRequest | DataTablesValuesListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTableValuesResponse, ListDataTableValuesErrorBody]:
        """Lists values stored in a data table with optional filtering by record IDs or primary attribute values.
        Returns the raw stored values along with metadata such as lock versions and modification timestamps.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/list"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesListRequest | DataTablesValuesListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataTableValuesResponse],
            error_mapper=list_data_table_values_error_mapper,
            request_options=request_options,
        )

    def list_object_type_attribute_values(
        self,
        domain_name: str,
        object_type_name: str,
        attribute_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListObjectTypeAttributeValuesResponse, ListObjectTypeAttributeValuesErrorBody]:
        """The ListObjectTypeAttributeValues API provides access to the most recent distinct values for any specified
        attribute, making it valuable for real-time data validation and consistency checks within your object types.
        This API works across domain, supporting both custom and standard object types. The API accepts the object type
        name, attribute name, and domain name as input parameters and returns values up to the storage limit of
        approximately 350KB.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            attribute_name: The attribute name.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page. Valid Range: Minimum value of 1. Maximum value
                of 100. If not provided default as 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/object-types/{ObjectTypeName}/attributes/{AttributeName}/values"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("ObjectTypeName", object_type_name),
                param[str]("AttributeName", attribute_name),
            ],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListObjectTypeAttributeValuesResponse],
            error_mapper=list_object_type_attribute_values_error_mapper,
            request_options=request_options,
        )

    def list_profile_attribute_values(
        self, domain_name: str, attribute_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileAttributeValuesResponse, ListProfileAttributeValuesErrorBody]:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            attribute_name: The attribute name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/profile-attributes/{AttributeName}/values"),
            path_params=[param[str]("DomainName", domain_name), param[str]("AttributeName", attribute_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileAttributeValuesResponse],
            error_mapper=list_profile_attribute_values_error_mapper,
            request_options=request_options,
        )

    def update_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataTablePrimaryValuesResponse, UpdateDataTablePrimaryValuesErrorBody]:
        """Updates the primary values for a record. This operation affects all existing values that are currently
        associated to the record and its primary values. Users that have restrictions on attributes and/or primary
        values are not authorized to use this endpoint. The combination of new primary values must be unique within the
        table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/update-primary"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDataTablePrimaryValuesResponse],
            error_mapper=update_data_table_primary_values_error_mapper,
            request_options=request_options,
        )


class AsyncValuesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_create_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchCreateDataTableValueResponse, BatchCreateDataTableValueErrorBody]:
        """Creates values for attributes in a data table. The value may be a default or it may be associated with a
        primary value. The value must pass all customer defined validation as well as the default validation for the
        value type. The operation must conform to Batch Operation API Standards. Although the standard specifies that
        successful and failed entities are listed separately in the response, authorization fails if any primary values
        or attributes are unauthorized. The combination of primary values and the attribute name serve as the identifier
        for the individual item request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If no alias is provided, the default behavior is identical to providing the $LATEST
                alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/create"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesCreateRequest | DataTablesValuesCreateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchCreateDataTableValueResponse],
            error_mapper=batch_create_data_table_value_error_mapper,
            request_options=request_options,
        )

    async def batch_delete_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDeleteDataTableValueResponse, BatchDeleteDataTableValueErrorBody]:
        """Deletes multiple values from a data table. API users may delete values at any time. When deletion is
        requested from the admin website, a warning is shown alerting the user of the most recent time the attribute and
        its values were accessed. System managed values are not deletable by customers.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/delete"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesDeleteRequest | DataTablesValuesDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDeleteDataTableValueResponse],
            error_mapper=batch_delete_data_table_value_error_mapper,
            request_options=request_options,
        )

    async def batch_describe_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDescribeDataTableValueResponse, BatchDescribeDataTableValueErrorBody]:
        """Retrieves multiple values from a data table without evaluating expressions. Returns the raw stored values
        along with metadata such as lock versions and modification timestamps. "Describe" is a deprecated term but is
        allowed to maintain consistency with existing operations.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/describe"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesDescribeRequest | DataTablesValuesDescribeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDescribeDataTableValueResponse],
            error_mapper=batch_describe_data_table_value_error_mapper,
            request_options=request_options,
        )

    async def batch_update_data_table_value(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchUpdateDataTableValueResponse, BatchUpdateDataTableValueErrorBody]:
        """Updates multiple data table values using all properties from BatchCreateDataTableValue. System managed values
        are not modifiable by customers. The operation requires proper lock versions to prevent concurrent modification
        conflicts.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/update"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesUpdateRequest | DataTablesValuesUpdateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchUpdateDataTableValueResponse],
            error_mapper=batch_update_data_table_value_error_mapper,
            request_options=request_options,
        )

    async def evaluate_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EvaluateDataTableValuesResponse, EvaluateDataTableValuesErrorBody]:
        """Evaluates values at the time of the request and returns them. It considers the request's timezone or the
        table's timezone, in that order, when accessing time based tables. When a value is accessed, the accessor's
        identity and the time of access are saved alongside the value to help identify values that are actively in use.
        The term "Batch" is not included in the operation name since it does not meet all the criteria for a batch
        operation as specified in Batch Operations: Amazon Web Services API Standards.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/evaluate"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesEvaluateRequest | DataTablesValuesEvaluateRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[EvaluateDataTableValuesResponse],
            error_mapper=evaluate_data_table_values_error_mapper,
            request_options=request_options,
        )

    async def list_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTablePrimaryValuesResponse, ListDataTablePrimaryValuesErrorBody]:
        """Lists all primary value combinations for a given data table. Returns the unique combinations of primary
        attribute values that identify records in the table. Up to 100 records are returned per request.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose primary values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table primary values to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/list-primary"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesListPrimaryRequest | DataTablesValuesListPrimaryRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataTablePrimaryValuesResponse],
            error_mapper=list_data_table_primary_values_error_mapper,
            request_options=request_options,
        )

    async def list_data_table_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DataTablesValuesListRequest | DataTablesValuesListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataTableValuesResponse, ListDataTableValuesErrorBody]:
        """Lists values stored in a data table with optional filtering by record IDs or primary attribute values.
        Returns the raw stored values along with metadata such as lock versions and modification timestamps.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table whose values should be listed.
            next_token: Specify the pagination token from a previous request to retrieve the next page of results.
            max_results: The maximum number of data table values to return in one page of results.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/list"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesListRequest | DataTablesValuesListRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataTableValuesResponse],
            error_mapper=list_data_table_values_error_mapper,
            request_options=request_options,
        )

    async def list_object_type_attribute_values(
        self,
        domain_name: str,
        object_type_name: str,
        attribute_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListObjectTypeAttributeValuesResponse, ListObjectTypeAttributeValuesErrorBody]:
        """The ListObjectTypeAttributeValues API provides access to the most recent distinct values for any specified
        attribute, making it valuable for real-time data validation and consistency checks within your object types.
        This API works across domain, supporting both custom and standard object types. The API accepts the object type
        name, attribute name, and domain name as input parameters and returns values up to the storage limit of
        approximately 350KB.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            attribute_name: The attribute name.
            next_token: The pagination token from the previous call.
            max_results: The maximum number of objects returned per page. Valid Range: Minimum value of 1. Maximum value
                of 100. If not provided default as 100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/object-types/{ObjectTypeName}/attributes/{AttributeName}/values"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("ObjectTypeName", object_type_name),
                param[str]("AttributeName", attribute_name),
            ],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListObjectTypeAttributeValuesResponse],
            error_mapper=list_object_type_attribute_values_error_mapper,
            request_options=request_options,
        )

    async def list_profile_attribute_values(
        self, domain_name: str, attribute_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileAttributeValuesResponse, ListProfileAttributeValuesErrorBody]:
        """Fetch the possible attribute values given the attribute name.

        Args:
            domain_name: The unique identifier of the domain.
            attribute_name: The attribute name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/profile-attributes/{AttributeName}/values"),
            path_params=[param[str]("DomainName", domain_name), param[str]("AttributeName", attribute_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileAttributeValuesResponse],
            error_mapper=list_profile_attribute_values_error_mapper,
            request_options=request_options,
        )

    async def update_data_table_primary_values(
        self,
        instance_id: str,
        data_table_id: str,
        *,
        body: DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDataTablePrimaryValuesResponse, UpdateDataTablePrimaryValuesErrorBody]:
        """Updates the primary values for a record. This operation affects all existing values that are currently
        associated to the record and its primary values. Users that have restrictions on attributes and/or primary
        values are not authorized to use this endpoint. The combination of new primary values must be unique within the
        table.

        Args:
            instance_id: The unique identifier for the Amazon Connect instance.
            data_table_id: The unique identifier for the data table. Must also accept the table ARN with or without a
                version alias. If the version is provided as part of the identifier or ARN, the version must be one of
                the two available system managed aliases, $SAVED or $LATEST.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/data-tables/{InstanceId}/{DataTableId}/values/update-primary"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("DataTableId", data_table_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataTablesValuesUpdatePrimaryRequest | DataTablesValuesUpdatePrimaryRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDataTablePrimaryValuesResponse],
            error_mapper=update_data_table_primary_values_error_mapper,
            request_options=request_options,
        )
