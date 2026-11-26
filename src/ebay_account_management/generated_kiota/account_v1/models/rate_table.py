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
    from .country_code_enum import CountryCodeEnum
    from .shipping_option_type_enum import ShippingOptionTypeEnum

@dataclass
class RateTable(AdditionalDataHolder, Parsable):
    """
    This type is used to provide details about each shipping rate table that is returned in the <b>getRateTables</b> response.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # A two-letter <a href="https://www.iso.org/iso-3166-country-codes.html " title="https://www.iso.org " target="_blank">ISO 3166</a> country code representing the eBay marketplace where the shipping rate table is defined.
    country_code: Optional[CountryCodeEnum] = None
    # This enumeration value returned here indicates whether the shipping rate table is a domestic or international shipping rate table.
    locality: Optional[ShippingOptionTypeEnum] = None
    # The seller-defined name for the shipping rate table.
    name: Optional[str] = None
    # A unique eBay-assigned ID for a seller's shipping rate table. These <b>rateTableId</b> values are used to associate shipping rate tables to fulfillment business policies or directly to listings through an add/revise/relist call in the Trading API.
    rate_table_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> RateTable:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: RateTable
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return RateTable()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum
        from .shipping_option_type_enum import ShippingOptionTypeEnum

        from .country_code_enum import CountryCodeEnum
        from .shipping_option_type_enum import ShippingOptionTypeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "countryCode": lambda n : setattr(self, 'country_code', n.get_enum_value(CountryCodeEnum)),
            "locality": lambda n : setattr(self, 'locality', n.get_enum_value(ShippingOptionTypeEnum)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "rateTableId": lambda n : setattr(self, 'rate_table_id', n.get_str_value()),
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
        writer.write_enum_value("countryCode", self.country_code)
        writer.write_enum_value("locality", self.locality)
        writer.write_str_value("name", self.name)
        writer.write_str_value("rateTableId", self.rate_table_id)
        writer.write_additional_data_value(self.additional_data)
    

