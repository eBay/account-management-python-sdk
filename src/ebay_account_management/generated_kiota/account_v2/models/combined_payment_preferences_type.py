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
    from .combined_payment_option_enum import CombinedPaymentOptionEnum

@dataclass
class CombinedPaymentPreferencesType(AdditionalDataHolder, Parsable):
    """
    This container is used to change the combined payment option. Sellers have the option to combine multiple line items from the same buyer into a combined invoice that can be paid for with one payment. See CombinedPaymentOptionEnum for a description of each value.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enum type defines the available options for handling combined payments when a seller allows multiple line items from the same buyer to be paid for with a single payment. See <code>CombinedPaymentOptionEnum</code> for a description of each value.
    combined_payment_option: Optional[CombinedPaymentOptionEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CombinedPaymentPreferencesType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CombinedPaymentPreferencesType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CombinedPaymentPreferencesType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .combined_payment_option_enum import CombinedPaymentOptionEnum

        from .combined_payment_option_enum import CombinedPaymentOptionEnum

        fields: dict[str, Callable[[Any], None]] = {
            "combinedPaymentOption": lambda n : setattr(self, 'combined_payment_option', n.get_enum_value(CombinedPaymentOptionEnum)),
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
        writer.write_enum_value("combinedPaymentOption", self.combined_payment_option)
        writer.write_additional_data_value(self.additional_data)
    

