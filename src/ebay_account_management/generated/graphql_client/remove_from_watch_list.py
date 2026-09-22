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
from .enums import WatchListRemoveFailureReason


class RemoveFromWatchList(BaseModel):
    remove_from_watch_list: Union[
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailure",
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailure",
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListSuccess",
    ] = Field(alias="removeFromWatchList", discriminator="typename__")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailure(BaseModel):
    typename__: Literal["RemoveFromWatchListFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    failed_items: list[
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailureFailedItems"
    ] = Field(alias="failedItems")
    error_message: str = Field(alias="errorMessage")
    watch_list_count: int = Field(alias="watchListCount")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailureFailedItems(
    BaseModel
):
    item: "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailureFailedItemsItem"
    reason: WatchListRemoveFailureReason


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailureFailedItemsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailure(
    BaseModel
):
    typename__: Literal["RemoveFromWatchListPartialFailure"] = Field(alias="__typename")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")
    failed_items: list[
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureFailedItems"
    ] = Field(alias="failedItems")
    number_of_items_unwatched: int = Field(alias="numberOfItemsUnwatched")
    removed_items: list[
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureRemovedItems"
    ] = Field(alias="removedItems")
    watch_list_count: int = Field(alias="watchListCount")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureFailedItems(
    BaseModel
):
    item: "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureFailedItemsItem"
    reason: WatchListRemoveFailureReason


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureFailedItemsItem(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureRemovedItems(
    BaseModel
):
    item_id: str = Field(alias="itemId")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListSuccess(BaseModel):
    typename__: Literal["RemoveFromWatchListSuccess"] = Field(alias="__typename")
    number_of_items_unwatched: int = Field(alias="numberOfItemsUnwatched")
    watch_list_count: int = Field(alias="watchListCount")
    removed_items: list[
        "RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListSuccessRemovedItems"
    ] = Field(alias="removedItems")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListSuccessRemovedItems(
    BaseModel
):
    item_id: str = Field(alias="itemId")


RemoveFromWatchList.model_rebuild()
RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailure.model_rebuild()
RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListFailureFailedItems.model_rebuild()
RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailure.model_rebuild()
RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListPartialFailureFailedItems.model_rebuild()
RemoveFromWatchListRemoveFromWatchListRemoveFromWatchListSuccess.model_rebuild()
