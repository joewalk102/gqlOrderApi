# `populate_data` Management Command

Populates the database with realistic, randomly generated order data.

## Usage

```bash
# Run with all defaults
python manage.py populate_data

# Customise the amount of data
python manage.py populate_data --users 50 --products 200 --invoices 300

# Wipe existing data first, then populate
python manage.py populate_data --clear

# Reproducible run using a fixed seed
python manage.py populate_data --seed 42
```

## Options

| Option | Default | Description |
|---|---|---|
| `--users N` | `30` | Number of `User` records to create. |
| `--products N` | `60` | Number of `Product` records to create. |
| `--invoices N` | `120` | Number of `Invoice` records to create. |
| `--max-addresses N` | `3` | Maximum number of `Address` records per user. Each user always gets at least **1** address; the actual count is random between 1 and this value. |
| `--max-line-items N` | `50` | Maximum number of distinct products per invoice. The actual count is random between **1** and this value. |
| `--clear` | `False` | Delete **all** existing `InvoiceProduct`, `Invoice`, `Address`, `Product`, and `User` records before populating. |
| `--seed N` | *(none)* | Integer seed for Python's `random` module and Faker, allowing fully reproducible output across runs. |

## What gets generated

- **Users** — realistic usernames, full names, and email addresses; ~10% chance of being inactive.
- **Addresses** — US street addresses with city, 2-letter state code, and zip code. Each user receives 1–`max-addresses` addresses labelled with a `location_type` (`home`, `work`, `billing`, `shipping`).
- **Products** — drawn from a 50-item tech product catalogue. Each product gets a unique SKU (`PREFIX-NNNN-XX`), a random name variant suffix (e.g. *Pro*, *Lite*, *Max*), and an MSRP within a realistic per-category price range.
- **Invoices** — each invoice is assigned to a random user. Shipping and billing addresses are always valid addresses belonging to that user. Line items use distinct products with quantities of 1–20 and unit prices within ±30% of the product's MSRP. The `order_total` is always the exact sum of all line items.

