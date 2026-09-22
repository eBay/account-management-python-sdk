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

from typing import Annotated, Literal, Optional, Union

from pydantic import Field

from .base_model import BaseModel


class CreateOrReplaceUserNote(BaseModel):
    create_or_replace_user_note: Optional[
        Annotated[
            Union[
                "CreateOrReplaceUserNoteCreateOrReplaceUserNoteCreateOrReplaceUserNoteSuccess",
                "CreateOrReplaceUserNoteCreateOrReplaceUserNoteReferenceArgumentsNotFound",
            ],
            Field(discriminator="typename__"),
        ]
    ] = Field(alias="createOrReplaceUserNote")


class CreateOrReplaceUserNoteCreateOrReplaceUserNoteCreateOrReplaceUserNoteSuccess(
    BaseModel
):
    typename__: Literal["CreateOrReplaceUserNoteSuccess"] = Field(alias="__typename")
    user_note: "CreateOrReplaceUserNoteCreateOrReplaceUserNoteCreateOrReplaceUserNoteSuccessUserNote" = Field(
        alias="userNote"
    )


class CreateOrReplaceUserNoteCreateOrReplaceUserNoteCreateOrReplaceUserNoteSuccessUserNote(
    BaseModel
):
    note: str
    order_line_item_id: Optional[str] = Field(alias="orderLineItemId")


class CreateOrReplaceUserNoteCreateOrReplaceUserNoteReferenceArgumentsNotFound(
    BaseModel
):
    typename__: Literal["ReferenceArgumentsNotFound"] = Field(alias="__typename")
    argument_names: list[str] = Field(alias="argumentNames")
    error_code: str = Field(alias="errorCode")
    error_message: str = Field(alias="errorMessage")


CreateOrReplaceUserNote.model_rebuild()
CreateOrReplaceUserNoteCreateOrReplaceUserNoteCreateOrReplaceUserNoteSuccess.model_rebuild()
