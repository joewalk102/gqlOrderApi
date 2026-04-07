"""
AI GENERATED
Management command to populate the database with realistic random data.

Usage:
    python manage.py populate_data
    python manage.py populate_data --users 50 --products 200 --invoices 300
    python manage.py populate_data --clear   # wipe existing data first
"""

import decimal
import random

from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker

from orders.models import Address
from orders.models import Invoice
from orders.models import InvoiceProduct
from orders.models import Product
from orders.models import User

fake = Faker("en_US")

# ---------------------------------------------------------------------------
# Believable product catalogue data
# ---------------------------------------------------------------------------
PRODUCT_CATALOGUE = [
    # (display_name, sku_prefix, msrp_range)
    ("Wireless Noise-Cancelling Headphones", "AUDIO", (49.99, 349.99)),
    ("Bluetooth Speaker", "AUDIO", (19.99, 199.99)),
    ("USB-C Charging Cable (6ft)", "CABLE", (9.99, 29.99)),
    ("Laptop Stand", "DESK", (24.99, 89.99)),
    ("Mechanical Keyboard", "PERIPH", (59.99, 249.99)),
    ("Ergonomic Mouse", "PERIPH", (29.99, 129.99)),
    ('27" 4K Monitor', "DISP", (299.99, 799.99)),
    ("Webcam 1080p", "CAM", (39.99, 149.99)),
    ("External SSD 1TB", "STORAGE", (79.99, 199.99)),
    ("USB Hub 7-Port", "HUB", (19.99, 59.99)),
    ("LED Desk Lamp", "LIGHT", (14.99, 69.99)),
    ("Cable Management Kit", "DESK", (9.99, 34.99)),
    ('Laptop Sleeve 15"', "BAG", (14.99, 49.99)),
    ("Wireless Charging Pad", "CHARGE", (14.99, 59.99)),
    ("Smart Plug Wi-Fi", "SMART", (12.99, 39.99)),
    ("HDMI 2.1 Cable (10ft)", "CABLE", (12.99, 44.99)),
    ("Portable Battery Pack 20000mAh", "CHARGE", (29.99, 89.99)),
    ("Screen Cleaning Kit", "CLEAN", (6.99, 24.99)),
    ("Gaming Chair", "FURN", (149.99, 599.99)),
    ("Adjustable Standing Desk", "FURN", (249.99, 999.99)),
    ("Desk Mat XL", "DESK", (19.99, 59.99)),
    ("Microphone USB Condenser", "AUDIO", (39.99, 199.99)),
    ('Ring Light 18"', "LIGHT", (29.99, 99.99)),
    ("Graphics Tablet", "INPUT", (49.99, 299.99)),
    ("VR Headset", "VR", (199.99, 499.99)),
    ("Smart Watch", "WEAR", (99.99, 399.99)),
    ("Fitness Tracker Band", "WEAR", (29.99, 129.99)),
    ("Noise-Cancelling Earbuds", "AUDIO", (49.99, 249.99)),
    ('Portable Monitor 15.6"', "DISP", (119.99, 299.99)),
    ("NVMe SSD 512GB", "STORAGE", (49.99, 129.99)),
    ("RAM 16GB DDR5", "MEMORY", (49.99, 149.99)),
    ("CPU Cooling Fan", "COOL", (19.99, 89.99)),
    ("ARGB Case Fan Set", "COOL", (14.99, 59.99)),
    ("PC Case Mid-Tower", "CASE", (49.99, 199.99)),
    ("Modular Power Supply 750W", "PSU", (79.99, 199.99)),
    ("Streaming Deck", "STREAM", (99.99, 249.99)),
    ("Green Screen Kit", "STREAM", (39.99, 129.99)),
    ("Surge Protector 8-Outlet", "ELEC", (19.99, 69.99)),
    ("Smart Home Hub", "SMART", (49.99, 149.99)),
    ("Security Camera Indoor", "SECUR", (24.99, 99.99)),
    ("Wi-Fi Range Extender", "NET", (19.99, 79.99)),
    ("Mesh Wi-Fi Router 3-Pack", "NET", (99.99, 349.99)),
    ("Network Switch 8-Port", "NET", (19.99, 89.99)),
    ("Cat6 Ethernet Cable 25ft", "NET", (9.99, 24.99)),
    ("Keyboard Wrist Rest", "PERIPH", (12.99, 39.99)),
    ("Monitor Arm Dual", "DESK", (39.99, 149.99)),
    ("Document Scanner", "SCAN", (69.99, 249.99)),
    ("Label Maker", "OFFICE", (19.99, 79.99)),
    ("Shredder Cross-Cut", "OFFICE", (39.99, 149.99)),
    ("Laser Printer", "PRINT", (99.99, 399.99)),
]

LOCATION_TYPES = ["home", "work", "home", "home", "work", "billing", "shipping"]

US_STATES = [
    "AL",
    "AK",
    "AZ",
    "AR",
    "CA",
    "CO",
    "CT",
    "DE",
    "FL",
    "GA",
    "HI",
    "ID",
    "IL",
    "IN",
    "IA",
    "KS",
    "KY",
    "LA",
    "ME",
    "MD",
    "MA",
    "MI",
    "MN",
    "MS",
    "MO",
    "MT",
    "NE",
    "NV",
    "NH",
    "NJ",
    "NM",
    "NY",
    "NC",
    "ND",
    "OH",
    "OK",
    "OR",
    "PA",
    "RI",
    "SC",
    "SD",
    "TN",
    "TX",
    "UT",
    "VT",
    "VA",
    "WA",
    "WV",
    "WI",
    "WY",
]


def rand_price_near(msrp: float) -> decimal.Decimal:
    """Return a unit price within ±30 % of MSRP, rounded to 2dp."""
    factor = random.uniform(0.70, 1.30)
    return decimal.Decimal(f"{msrp * factor:.2f}")


def make_sku(prefix: str) -> str:
    return f"{prefix}-{random.randint(1000, 9999)}-{fake.lexify('??').upper()}"


class Command(BaseCommand):
    help = "Populate the database with realistic random order data."

    def add_arguments(self, parser):
        parser.add_argument(
            "--users",
            type=int,
            default=30,
            help="Number of users to create (default: 30)",
        )
        parser.add_argument(
            "--products",
            type=int,
            default=60,
            help="Number of products to create (default: 60)",
        )
        parser.add_argument(
            "--invoices",
            type=int,
            default=120,
            help="Number of invoices to create (default: 120)",
        )
        parser.add_argument(
            "--max-addresses",
            type=int,
            default=3,
            help="Maximum addresses per user (default: 3, minimum is 1)",
        )
        parser.add_argument(
            "--max-line-items",
            type=int,
            default=50,
            help="Maximum products per invoice (default: 50)",
        )
        parser.add_argument(
            "--clear",
            action="store_true",
            default=False,
            help="Delete all existing data before populating",
        )
        parser.add_argument(
            "--seed",
            type=int,
            default=None,
            help="Optional random seed for reproducible results",
        )

    def handle(self, *args, **options):
        if options["seed"] is not None:
            random.seed(options["seed"])
            Faker.seed(options["seed"])
            self.stdout.write(f"Using random seed: {options['seed']}")

        if options["clear"]:
            self.stdout.write(self.style.WARNING("Clearing existing data..."))
            InvoiceProduct.objects.all().delete()
            Invoice.objects.all().delete()
            Address.objects.all().delete()
            Product.objects.all().delete()
            User.objects.all().delete()
            self.stdout.write(self.style.SUCCESS("All data cleared."))

        with transaction.atomic():
            users = self._create_users(options["users"], options["max_addresses"])
            products = self._create_products(options["products"])
            self._create_invoices(
                options["invoices"], users, products, options["max_line_items"]
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"\n✓ Done! Created:"
                f"\n  • {options['users']} users"
                f"\n  • {sum(len(a) for a in users.values())} addresses"
                f"\n  • {len(products)} products"
                f"\n  • {options['invoices']} invoices"
            )
        )

    # ------------------------------------------------------------------
    # Creators
    # ------------------------------------------------------------------

    def _create_users(self, count: int, max_addresses: int) -> dict:
        """Create users and their addresses. Returns {user: [addresses]}."""
        self.stdout.write(f"Creating {count} users…")
        users = {}
        used_usernames: set = set()
        used_emails: set = set()

        for _ in range(count):
            profile = fake.simple_profile()
            first, *rest = profile["name"].split()
            last = " ".join(rest) if rest else fake.last_name()

            # Ensure unique username
            username = profile["username"]
            while (
                username in used_usernames
                or User.objects.filter(username=username).exists()
            ):
                username = fake.unique.user_name()
            used_usernames.add(username)

            # Ensure unique email
            email = profile["mail"]
            while email in used_emails or User.objects.filter(email=email).exists():
                email = fake.unique.email()
            used_emails.add(email)

            user = User.objects.create(
                username=username,
                first_name=first,
                last_name=last,
                email=email,
                active=random.choices([True, False], weights=[90, 10])[0],
            )

            addresses = self._create_addresses_for_user(user, max_addresses)
            users[user] = addresses

        return users

    def _create_addresses_for_user(self, user: User, max_addresses: int) -> list:
        """Create 1–max_addresses addresses for a single user."""
        num_addresses = random.randint(1, max(1, max_addresses))
        addresses = []
        used_types = set()

        for i in range(num_addresses):
            loc_type = random.choice(LOCATION_TYPES)
            # Avoid exact duplicate location_type on same user (just relabel)
            if loc_type in used_types:
                loc_type = f"{loc_type}_{i+1}"
            used_types.add(loc_type)

            addr = Address.objects.create(
                user=user,
                location_type=loc_type,
                street=fake.street_address(),
                city=fake.city(),
                state=random.choice(US_STATES),
                zip_code=fake.zipcode(),
            )
            addresses.append(addr)

        return addresses

    def _create_products(self, count: int) -> list:
        """Create `count` products drawn from the catalogue with unique SKUs."""
        self.stdout.write(f"Creating {count} products…")
        products = []
        used_skus = set()

        for _ in range(count):
            template = random.choice(PRODUCT_CATALOGUE)
            name, sku_prefix, (low, high) = template
            msrp = round(random.uniform(low, high), 2)

            # Guarantee unique SKU
            sku = make_sku(sku_prefix)
            while sku in used_skus:
                sku = make_sku(sku_prefix)
            used_skus.add(sku)

            # Add a slight variation to the display name to avoid all duplicates
            variant = random.choice(
                ["", " Pro", " Lite", " Plus", " SE", " Max", " Mini", " v2", ""]
            )
            display_name = f"{name}{variant}".strip()

            product = Product.objects.create(
                display_name=display_name,
                sku=sku,
                msrp=decimal.Decimal(f"{msrp:.2f}"),
            )
            products.append(product)

        return products

    def _create_invoices(
        self,
        count: int,
        users: dict,
        products: list,
        max_line_items: int,
    ) -> None:
        """Create invoices with line items, ensuring all FKs are valid."""
        self.stdout.write(f"Creating {count} invoices with line items…")

        user_list = list(users.keys())

        for invoice_num in range(count):
            user = random.choice(user_list)
            user_addresses = users[user]

            # Pick shipping & billing addresses from this user's addresses
            if len(user_addresses) == 1:
                shipping_addr = user_addresses[0]
                billing_addr = user_addresses[0]
            else:
                shipping_addr, billing_addr = random.choices(user_addresses, k=2)

            # Create invoice with a placeholder total (updated after line items)
            invoice = Invoice.objects.create(
                user=user,
                order_total=decimal.Decimal("0.00"),
                shipping_address=shipping_addr,
                billing_address=billing_addr,
            )

            # Random 1–max_line_items distinct products
            num_items = random.randint(1, max(1, max_line_items))
            chosen_products = random.sample(products, min(num_items, len(products)))

            running_total = decimal.Decimal("0.00")
            line_items = []

            for product in chosen_products:
                qty = random.randint(1, 20)
                unit_price = rand_price_near(float(product.msrp))
                line_total = unit_price * qty
                running_total += line_total

                line_items.append(
                    InvoiceProduct(
                        invoice=invoice,
                        product=product,
                        quantity=qty,
                        unit_price=unit_price,
                    )
                )

            InvoiceProduct.objects.bulk_create(line_items)

            # Update the invoice total to match actual line items
            invoice.order_total = running_total
            invoice.save(update_fields=["order_total"])

            if (invoice_num + 1) % 50 == 0 or (invoice_num + 1) == count:
                self.stdout.write(f"  … {invoice_num + 1}/{count} invoices created")
