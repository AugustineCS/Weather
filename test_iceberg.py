# test_iceberg.py
from pyiceberg.catalog import load_catalog
from pyiceberg.schema import Schema
from pyiceberg.types import NestedField, StringType, DoubleType

# Step 1: Use a local filesystem catalog
catalog = load_catalog(
    "local",
    **{"uri": "file:/home/unix/iceberg_catalog"}  # adjust path if needed
)

# Step 2: Define schema
schema = Schema(
    NestedField(1, "city", StringType(), required=True),
    NestedField(2, "temperature", DoubleType(), required=True)
)

# Step 3: Create Iceberg table
table = catalog.create_table(
    identifier=("weather", "city_temp"),
    schema=schema
)

print(" Iceberg table created:", table.name())
