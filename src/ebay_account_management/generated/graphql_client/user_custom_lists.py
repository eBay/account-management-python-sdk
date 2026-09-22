# Copyright 2026 eBay Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from typing import Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import CustomListFailureReason


class UserCustomLists(BaseModel):
    user_custom_lists: Union[
        "UserCustomListsUserCustomListsUserCustomListsFailure",
        "UserCustomListsUserCustomListsUserCustomListsPartialFailure",
        "UserCustomListsUserCustomListsUserCustomListsSuccess",
    ] = Field(alias="userCustomLists", discriminator="typename__")


class UserCustomListsUserCustomListsUserCustomListsFailure(BaseModel):
    typename__: Literal["UserCustomListsFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failed_custom_lists: list[
        "UserCustomListsUserCustomListsUserCustomListsFailureFailedCustomLists"
    ] = Field(alias="failedCustomLists")


class UserCustomListsUserCustomListsUserCustomListsFailureFailedCustomLists(BaseModel):
    custom_list_id: str = Field(alias="customListId")
    reason: CustomListFailureReason


class UserCustomListsUserCustomListsUserCustomListsPartialFailure(BaseModel):
    typename__: Literal["UserCustomListsPartialFailure"] = Field(alias="__typename")
    custom_lists: list[
        "UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomLists"
    ] = Field(alias="customLists")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failed_custom_lists: list[
        "UserCustomListsUserCustomListsUserCustomListsPartialFailureFailedCustomLists"
    ] = Field(alias="failedCustomLists")
    total_count: int = Field(alias="totalCount")


class UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomLists(BaseModel):
    custom_list_id: str = Field(alias="customListId")
    item_count: int = Field(alias="itemCount")
    items: "UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItems"
    name: str


class UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItems(
    BaseModel
):
    pagination: Optional[
        "UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsPagination"
    ]
    results: list[
        "UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsResults"
    ]


class UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsResults(
    BaseModel
):
    added_at: str = Field(alias="addedAt")
    item: "UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsResultsItem"


class UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsResultsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class UserCustomListsUserCustomListsUserCustomListsPartialFailureFailedCustomLists(
    BaseModel
):
    custom_list_id: str = Field(alias="customListId")
    reason: CustomListFailureReason


class UserCustomListsUserCustomListsUserCustomListsSuccess(BaseModel):
    typename__: Literal["UserCustomListsSuccess"] = Field(alias="__typename")
    custom_lists: list[
        "UserCustomListsUserCustomListsUserCustomListsSuccessCustomLists"
    ] = Field(alias="customLists")
    total_count: int = Field(alias="totalCount")


class UserCustomListsUserCustomListsUserCustomListsSuccessCustomLists(BaseModel):
    custom_list_id: str = Field(alias="customListId")
    item_count: int = Field(alias="itemCount")
    items: "UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItems"
    name: str


class UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItems(BaseModel):
    pagination: Optional[
        "UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsPagination"
    ]
    results: list[
        "UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsResults"
    ]


class UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsPagination(
    BaseModel
):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


class UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsResults(
    BaseModel
):
    added_at: str = Field(alias="addedAt")
    item: "UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsResultsItem"


class UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsResultsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


UserCustomLists.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsFailure.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsPartialFailure.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomLists.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItems.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsPartialFailureCustomListsItemsResults.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsSuccess.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsSuccessCustomLists.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItems.model_rebuild()
UserCustomListsUserCustomListsUserCustomListsSuccessCustomListsItemsResults.model_rebuild()
