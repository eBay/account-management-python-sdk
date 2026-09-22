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

from typing import Optional

from pydantic import Field

from .base_model import BaseModel
from .enums import CurrencyAlpha3Code


class UserWatchList(BaseModel):
    user_watch_list: "UserWatchListUserWatchList" = Field(alias="userWatchList")


class UserWatchListUserWatchList(BaseModel):
    items: list["UserWatchListUserWatchListItems"]
    pagination: Optional["UserWatchListUserWatchListPagination"]
    watch_list_count: int = Field(alias="watchListCount")
    watch_list_maximum: int = Field(alias="watchListMaximum")


class UserWatchListUserWatchListItems(BaseModel):
    item: "UserWatchListUserWatchListItemsItem"
    started_watching_at: str = Field(alias="startedWatchingAt")
    started_watching_price: "UserWatchListUserWatchListItemsStartedWatchingPrice" = (
        Field(alias="startedWatchingPrice")
    )


class UserWatchListUserWatchListItemsItem(BaseModel):
    item_id: str = Field(alias="itemId")
    user_notes: list["UserWatchListUserWatchListItemsItemUserNotes"] = Field(
        alias="userNotes"
    )


class UserWatchListUserWatchListItemsItemUserNotes(BaseModel):
    note: str
    order_line_item_id: Optional[str] = Field(alias="orderLineItemId")


class UserWatchListUserWatchListItemsStartedWatchingPrice(BaseModel):
    original: Optional["UserWatchListUserWatchListItemsStartedWatchingPriceOriginal"]


class UserWatchListUserWatchListItemsStartedWatchingPriceOriginal(BaseModel):
    currency: Optional[CurrencyAlpha3Code]
    value: str


class UserWatchListUserWatchListPagination(BaseModel):
    next_cursor: Optional[str] = Field(alias="nextCursor")
    previous_cursor: Optional[str] = Field(alias="previousCursor")


UserWatchList.model_rebuild()
UserWatchListUserWatchList.model_rebuild()
UserWatchListUserWatchListItems.model_rebuild()
UserWatchListUserWatchListItemsItem.model_rebuild()
UserWatchListUserWatchListItemsStartedWatchingPrice.model_rebuild()
