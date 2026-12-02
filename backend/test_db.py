from app.models.database_models import Base
from app.database import engine

try:
    print("SQLAlchemy Models Loaded Successfully!")

    print("\nRegistered Tables:")
    for table in Base.metadata.sorted_tables:
        print(table.name)

    print("\nTotal Models:", len(Base.metadata.tables))

except Exception as e:
    print("Model Error:", e)