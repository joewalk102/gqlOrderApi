# schema.py
import strawberry
import strawberry_django
from strawberry_django.optimizer import DjangoOptimizerExtension

from orders.types import Address
from orders.types import Invoice
from orders.types import InvoiceProduct
from orders.types import Product
from orders.types import User


@strawberry.type
class Query:
    user: User = strawberry_django.field()
    users: list[User] = strawberry_django.field()
    invoice: Invoice = strawberry_django.field()
    invoices: list[Invoice] = strawberry_django.field()
    invoiceProduct: InvoiceProduct = strawberry_django.field()
    invoiceProducts: list[InvoiceProduct] = strawberry_django.field()
    product: Product = strawberry_django.field()
    products: list[Product] = strawberry_django.field()
    address: Address = strawberry_django.field()
    addresses: list[Address] = strawberry_django.field()


schema = strawberry.Schema(
    query=Query,
    extensions=[DjangoOptimizerExtension],
)
