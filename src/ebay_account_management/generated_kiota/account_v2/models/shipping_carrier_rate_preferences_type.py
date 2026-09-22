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
    from .fedex_rate_option_enum import FedexRateOptionEnum
    from .u_p_s_rate_option_enum import UPSRateOptionEnum

@dataclass
class ShippingCarrierRatePreferencesType(AdditionalDataHolder, Parsable):
    """
    This field is included if the seller wishes to add or modify the shipping carrier rate type that is available to the seller. This field is only returned if set. </br><b>Note</b>: This container is only applicable to the eBay US marketplace.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # This enum is included if the seller wishes to add or modify the FedEx shipping carrier rate. </br><b>Note</b>: This preference is only applicable to the eBay US marketplace.
    fedex_rate_option: Optional[FedexRateOptionEnum] = None
    # This enum is included if the seller wishes to add or modify the UPS shipping carrier rate. </br><b>Note</b>: This preference is only applicable to the eBay US marketplace.
    ups_rate_option: Optional[UPSRateOptionEnum] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ShippingCarrierRatePreferencesType:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ShippingCarrierRatePreferencesType
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ShippingCarrierRatePreferencesType()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .fedex_rate_option_enum import FedexRateOptionEnum
        from .u_p_s_rate_option_enum import UPSRateOptionEnum

        from .fedex_rate_option_enum import FedexRateOptionEnum
        from .u_p_s_rate_option_enum import UPSRateOptionEnum

        fields: dict[str, Callable[[Any], None]] = {
            "fedexRateOption": lambda n : setattr(self, 'fedex_rate_option', n.get_enum_value(FedexRateOptionEnum)),
            "upsRateOption": lambda n : setattr(self, 'ups_rate_option', n.get_enum_value(UPSRateOptionEnum)),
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
        writer.write_enum_value("fedexRateOption", self.fedex_rate_option)
        writer.write_enum_value("upsRateOption", self.ups_rate_option)
        writer.write_additional_data_value(self.additional_data)
    

