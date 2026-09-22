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

if TYPE_CHECKING:
    from .amount import Amount
    from .booking_entry_enum import BookingEntryEnum

@dataclass
class BalanceAdjustment(AdditionalDataHolder, Parsable):
    """
    This type is used by the <b>balanceAdjustment</b> container, which shows the seller payout balance that will be applied toward the charges outlined in the <b>charges</b> array.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The seller payout balance amount that will be applied toward the charges outlined in the <b>charges</b> array.
    adjustment_amount: Optional[Amount] = None
    # The enumeration value returned here indicates if the charge is a <code>DEBIT</code> or a <code>CREDIT</code> to the seller. Generally, all transfer transaction types are going to be <code>DEBIT</code>, since the money is being transferred from the seller to eBay.
    adjustment_type: Optional[BookingEntryEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BalanceAdjustment:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BalanceAdjustment
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BalanceAdjustment()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .booking_entry_enum import BookingEntryEnum

        from .amount import Amount
        from .booking_entry_enum import BookingEntryEnum

        fields: dict[str, Callable[[Any], None]] = {
            "adjustmentAmount": lambda n : setattr(self, 'adjustment_amount', n.get_object_value(Amount)),
            "adjustmentType": lambda n : setattr(self, 'adjustment_type', n.get_enum_value(BookingEntryEnum)),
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
        writer.write_object_value("adjustmentAmount", self.adjustment_amount)
        writer.write_enum_value("adjustmentType", self.adjustment_type)
        writer.write_additional_data_value(self.additional_data)
    

