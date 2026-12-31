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

@dataclass
class SalesTax(AdditionalDataHolder, Parsable):
    """
    This type is used to provide sales tax settings for a specific tax jurisdiction.
    """
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The country code enumeration value identifies the country to which this sales tax rate applies.<br><br><span class="tablenote"><b>Note:</b> Sales-tax tables are available only for the US and Canada marketplaces. Therefore, the only supported values are:<ul><li><code>US</code></li><li><code>CA</code></li></ul></span>
    country_code: Optional[CountryCodeEnum] = None
    # A unique ID that identifies the sales tax jurisdiction to which the sales tax rate applies.<br><br><span class="tablenote"><b>Note:</b> When the returned <code>countryCode</code> is <code>US</code>, the only supported return values for <code>salesTaxJurisdictionId</code> are:<ul><li><code>AS</code> (American Samoa)</li><li><code>GU</code> (Guam)</li><li><code>MP</code> (Northern Mariana Islands)</li><li><code>PW</code> (Palau)</li><li><code>VI</code> (US Virgin Islands)</li></ul></span>
    sales_tax_jurisdiction_id: Optional[str] = None
    # The sales tax rate that will be applied to sales price. The <b>shippingAndHandlingTaxed</b> value will indicate whether or not sales tax is also applied to shipping and handling charges.<br><br>Although it is a string, a percentage value is returned here, such as <code>7.75</code>
    sales_tax_percentage: Optional[str] = None
    # If returned as <code>true</code>, sales tax is also applied to shipping and handling charges, and not just the total sales price of the order.
    shipping_and_handling_taxed: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SalesTax:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SalesTax
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SalesTax()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .country_code_enum import CountryCodeEnum

        from .country_code_enum import CountryCodeEnum

        fields: dict[str, Callable[[Any], None]] = {
            "countryCode": lambda n : setattr(self, 'country_code', n.get_enum_value(CountryCodeEnum)),
            "salesTaxJurisdictionId": lambda n : setattr(self, 'sales_tax_jurisdiction_id', n.get_str_value()),
            "salesTaxPercentage": lambda n : setattr(self, 'sales_tax_percentage', n.get_str_value()),
            "shippingAndHandlingTaxed": lambda n : setattr(self, 'shipping_and_handling_taxed', n.get_bool_value()),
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
        writer.write_str_value("salesTaxJurisdictionId", self.sales_tax_jurisdiction_id)
        writer.write_str_value("salesTaxPercentage", self.sales_tax_percentage)
        writer.write_bool_value("shippingAndHandlingTaxed", self.shipping_and_handling_taxed)
        writer.write_additional_data_value(self.additional_data)
    

