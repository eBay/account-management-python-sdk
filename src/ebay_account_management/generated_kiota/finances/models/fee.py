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
    from .fee_jurisdiction import FeeJurisdiction
    from .fee_type_enum import FeeTypeEnum

@dataclass
class Fee(AdditionalDataHolder, Parsable):
    """
    This type is used for provide information about a fee that is charged against an order.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The monetary amount charged for the fee.
    amount: Optional[Amount] = None
    # This type defines the jurisdiction associated with a fee. It identifies the geographic or regulatory context under which a specific fee is applied to an order.
    fee_jurisdiction: Optional[FeeJurisdiction] = None
    # A descriptive message that provides additional context about the fee applied to the order.
    fee_memo: Optional[str] = None
    # The enumeration value returned here indicates the type of fee that was deducted from the seller payout.
    fee_type: Optional[FeeTypeEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Fee:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Fee
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return Fee()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .amount import Amount
        from .fee_jurisdiction import FeeJurisdiction
        from .fee_type_enum import FeeTypeEnum

        from .amount import Amount
        from .fee_jurisdiction import FeeJurisdiction
        from .fee_type_enum import FeeTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_object_value(Amount)),
            "feeJurisdiction": lambda n : setattr(self, 'fee_jurisdiction', n.get_object_value(FeeJurisdiction)),
            "feeMemo": lambda n : setattr(self, 'fee_memo', n.get_str_value()),
            "feeType": lambda n : setattr(self, 'fee_type', n.get_enum_value(FeeTypeEnum)),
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
        writer.write_object_value("amount", self.amount)
        writer.write_object_value("feeJurisdiction", self.fee_jurisdiction)
        writer.write_str_value("feeMemo", self.fee_memo)
        writer.write_enum_value("feeType", self.fee_type)
        writer.write_additional_data_value(self.additional_data)
    

