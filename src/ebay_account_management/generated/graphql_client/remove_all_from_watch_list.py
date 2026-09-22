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


class RemoveAllFromWatchList(BaseModel):
    remove_all_from_watch_list: Union[
        "RemoveAllFromWatchListRemoveAllFromWatchListRemoveAllFromWatchListSuccess",
    ] = Field(alias="removeAllFromWatchList", discriminator="typename__")


class RemoveAllFromWatchListRemoveAllFromWatchListRemoveAllFromWatchListSuccess(
    BaseModel
):
    typename__: Literal["RemoveAllFromWatchListSuccess"] = Field(alias="__typename")
    number_of_items_unwatched: int = Field(alias="numberOfItemsUnwatched")


RemoveAllFromWatchList.model_rebuild()
