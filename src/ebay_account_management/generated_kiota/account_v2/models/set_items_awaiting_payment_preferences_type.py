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

from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class SetItemsAwaitingPaymentPreferencesType(AdditionalDataHolder, Parsable):
    """
    This container represents the seller's preferences for the items that are awaiting payment.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This boolean field is included if the seller wishes to toggle the setting that controls whether or not the line item should be automatically relisted when cancelled. For this field to be set to <code>true</code>, the <code>optInStatus</code> field should also be <code>true</code>. </br> <b>Note</b>: If the line item was part of an auction listing or a single-quantity fixed price listing, a new listing will actually be created. If the line item was part of a multiple-quantity fixed price listing, eBay will only adjust the quantity based on the cancelled line item’s quantity.
    auto_relist: Optional[bool] = None
    # This integer field is included if the seller wishes to set or change the number of business days without payment that must elapse before the line item is cancelled. This is a required field if the optInStatus field is <code>true</code>. </br><b>Note</b>: The supported integer values (representing business days) varies by eBay marketplace.
    delay_before_cancelling_commitment: Optional[int] = None
    # This array is used if the seller wishes to exclude one or more eBay users from the unpaid item assistance mechanism. The seller would need to manually cancel any unpaid line items for all users on this list. This array will not be returned if there are no users on the excluded users list. </br><b>Note</b>: The eBay public username is used for each excluded user, and a comma is used to delimit each user in the array.
    excluded_users: Optional[list[str]] = None
    # This boolean field is included if the seller wishes to toggle the setting that controls whether or not the seller is opted into the unpaid item assistance mechanism. If the seller is not opted in, no other fields under <code>itemsAwaitingPaymentPreferences</code> are applicable.
    opt_in_status: Optional[bool] = None
    # This boolean field is included and set to <code>true</code> if the seller wishes to remove all eBay users from the current excluded users list. If this field is included and set to <code>true</code>, the <code>excludedUsers</code> array should not be included.
    remove_all_excluded_users: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SetItemsAwaitingPaymentPreferencesType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SetItemsAwaitingPaymentPreferencesType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SetItemsAwaitingPaymentPreferencesType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "autoRelist": lambda n : setattr(self, 'auto_relist', n.get_bool_value()),
            "delayBeforeCancellingCommitment": lambda n : setattr(self, 'delay_before_cancelling_commitment', n.get_int_value()),
            "excludedUsers": lambda n : setattr(self, 'excluded_users', n.get_collection_of_primitive_values(str)),
            "optInStatus": lambda n : setattr(self, 'opt_in_status', n.get_bool_value()),
            "removeAllExcludedUsers": lambda n : setattr(self, 'remove_all_excluded_users', n.get_bool_value()),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_bool_value("autoRelist", self.auto_relist)
        writer.write_int_value("delayBeforeCancellingCommitment", self.delay_before_cancelling_commitment)
        writer.write_collection_of_primitive_values("excludedUsers", self.excluded_users)
        writer.write_bool_value("optInStatus", self.opt_in_status)
        writer.write_bool_value("removeAllExcludedUsers", self.remove_all_excluded_users)
        writer.write_additional_data_value(self.additional_data)
    

