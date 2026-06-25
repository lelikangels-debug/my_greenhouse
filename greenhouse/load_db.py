import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'greenhouse.settings')
django.setup()

# Импортируем все модели
from greenhouse_app.models import (
    Employee, Greenhouse, Crop, Seed, Fertilizer,
    Insecticide, Contractor, Purchase, Sale, Harvest
)

# ----- Здесь копируем ВЕСЬ код из функции load_data() из файла load_data.py -----
# (без обёртки def load_data() и без if __name__ == "__main__")

# Просто вставляем все строчки создания объектов, как они есть внутри функции,
# начиная с emp1 = Employee.objects.create(...) и заканчивая последним Harvest.

# В конце можно добавить:
print("✅ Данные загружены!")
