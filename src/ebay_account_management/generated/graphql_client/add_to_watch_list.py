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

from typing import Literal, Union

from pydantic import Field

from .base_model import BaseModel
from .enums import WatchListAddFailureReason


class AddToWatchList(BaseModel):
    add_to_watch_list: Union[
        "AddToWatchListAddToWatchListAddToWatchListFailure",
        "AddToWatchListAddToWatchListAddToWatchListPartialFailure",
        "AddToWatchListAddToWatchListAddToWatchListSuccess",
    ] = Field(alias="addToWatchList", discriminator="typename__")


class AddToWatchListAddToWatchListAddToWatchListFailure(BaseModel):
    typename__: Literal["AddToWatchListFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failed_items: list[
        "AddToWatchListAddToWatchListAddToWatchListFailureFailedItems"
    ] = Field(alias="failedItems")
    watch_list_count: int = Field(alias="watchListCount")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class AddToWatchListAddToWatchListAddToWatchListFailureFailedItems(BaseModel):
    item: "AddToWatchListAddToWatchListAddToWatchListFailureFailedItemsItem"
    reason: WatchListAddFailureReason


class AddToWatchListAddToWatchListAddToWatchListFailureFailedItemsItem(BaseModel):
    item_id: str = Field(alias="itemId")


class AddToWatchListAddToWatchListAddToWatchListPartialFailure(BaseModel):
    typename__: Literal["AddToWatchListPartialFailure"] = Field(alias="__typename")
    added_items: list[
        "AddToWatchListAddToWatchListAddToWatchListPartialFailureAddedItems"
    ] = Field(alias="addedItems")
    error_code: str = Field(alias="errorCode")
    failed_items: list[
        "AddToWatchListAddToWatchListAddToWatchListPartialFailureFailedItems"
    ] = Field(alias="failedItems")
    error_message: str = Field(alias="errorMessage")
    watch_list_count: int = Field(alias="watchListCount")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class AddToWatchListAddToWatchListAddToWatchListPartialFailureAddedItems(BaseModel):
    item_id: str = Field(alias="itemId")


class AddToWatchListAddToWatchListAddToWatchListPartialFailureFailedItems(BaseModel):
    item: "AddToWatchListAddToWatchListAddToWatchListPartialFailureFailedItemsItem"
    reason: WatchListAddFailureReason


class AddToWatchListAddToWatchListAddToWatchListPartialFailureFailedItemsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class AddToWatchListAddToWatchListAddToWatchListSuccess(BaseModel):
    typename__: Literal["AddToWatchListSuccess"] = Field(alias="__typename")
    added_items: list["AddToWatchListAddToWatchListAddToWatchListSuccessAddedItems"] = (
        Field(alias="addedItems")
    )
    watch_list_count: int = Field(alias="watchListCount")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class AddToWatchListAddToWatchListAddToWatchListSuccessAddedItems(BaseModel):
    item_id: str = Field(alias="itemId")


AddToWatchList.model_rebuild()
AddToWatchListAddToWatchListAddToWatchListFailure.model_rebuild()
AddToWatchListAddToWatchListAddToWatchListFailureFailedItems.model_rebuild()
AddToWatchListAddToWatchListAddToWatchListPartialFailure.model_rebuild()
AddToWatchListAddToWatchListAddToWatchListPartialFailureFailedItems.model_rebuild()
AddToWatchListAddToWatchListAddToWatchListSuccess.model_rebuild()
