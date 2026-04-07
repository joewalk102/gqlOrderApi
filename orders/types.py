from uuid import UUID

import strawberry_django
from strawberry import auto

from . import models


@strawberry_django.type(models.User)
class User:
    id: UUID
    first_name: auto
    last_name: auto
    email: auto
    active: auto
    invoices: list["Invoice"]
    addresses: list["Address"]


@strawberry_django.type(models.Invoice)
class Invoice:
    id: UUID
    order_total: auto
    shipping_address: "Address"
    billing_address: "Address"
    line_items: list["InvoiceProduct"]


@strawberry_django.type(models.InvoiceProduct)
class InvoiceProduct:
    id: UUID
    product: "Product"
    quantity: auto
    unit_price: auto
    invoice: "Invoice"


@strawberry_django.type(models.Product)
class Product:
    id: UUID
    display_name: auto
    sku: auto
    msrp: auto


@strawberry_django.type(models.Address)
class Address:
    id: UUID
    location_type: auto
    street: auto
    city: auto
    state: auto
    zip_code: auto
    user: "User"
