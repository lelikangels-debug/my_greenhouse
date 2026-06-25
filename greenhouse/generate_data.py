import os
import django
import random
from datetime import datetime, timedelta
from faker import Faker

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'greenhouse.settings')
django.setup()

from greenhouse_app.models import (
    Employee, Greenhouse, Crop, Seed, Fertilizer,
    Insecticide, Contractor, Purchase, Sale, Harvest
)

fake = Faker('ru_RU')  # русская локализация

# ---------- Константы ----------
EMPLOYEES_COUNT = 10
GREENHOUSES_COUNT = 10
CROPS_COUNT = 10
PRODUCTS_COUNT = 10  # общее число товаров (семена + удобрения + инсектициды)
CONTRACTORS_COUNT = 10
PURCHASES_COUNT = 100
SALES_COUNT = 100
HARVESTS_COUNT = 100   # если хотите 100 для урожайности, иначе поставьте 10

# Очистка старых данных (по желанию)
# Выполняется в порядке зависимостей (сначала дочерние, потом родительские)
print("🗑️ Удаление старых данных...")
Harvest.objects.all().delete()
Sale.objects.all().delete()
Purchase.objects.all().delete()
Seed.objects.all().delete()
Fertilizer.objects.all().delete()
Insecticide.objects.all().delete()
Contractor.objects.all().delete()
Crop.objects.all().delete()
Greenhouse.objects.all().delete()
Employee.objects.all().delete()
# Product удаляется каскадно через потомков

print("✅ Старые данные удалены.")

# ---------- 1. Сотрудники ----------
print("👤 Создание сотрудников...")
employees = []
for _ in range(EMPLOYEES_COUNT):
    emp = Employee.objects.create(
        full_name=fake.name_male() if random.choice([True, False]) else fake.name_female(),
        position=random.choice(['Директор', 'Главный агроном', 'Агроном', 'Бухгалтер', 'Рабочий', 'Менеджер', 'Инженер']),
        hire_date=fake.date_between(start_date='-5y', end_date='today'),
        salary=random.randint(30000, 100000)
    )
    employees.append(emp)

# ---------- 2. Теплицы ----------
print("🌿 Создание теплиц...")
greenhouses = []
for i in range(1, GREENHOUSES_COUNT + 1):
    gh = Greenhouse.objects.create(
        number=f"Т-{i}",
        area=random.randint(200, 1000),
        cover_type=random.choice(['Поликарбонат', 'Стекло', 'Плёнка', 'Сотовый поликарбонат']),
        climate_zone=random.choice(['Умеренная', 'Континентальная', 'Субтропическая'])
    )
    greenhouses.append(gh)

# ---------- 3. Культуры ----------
print("🌱 Создание культур...")
crops = []
crop_names = ['Томат', 'Огурец', 'Перец', 'Баклажан', 'Кабачок', 'Тыква', 'Арбуз', 'Дыня', 'Зелень (укроп)', 'Салат']
for name in crop_names:
    crop = Crop.objects.create(
        name=name,
        variety=fake.word() + ' ' + fake.word(),
        vegetation_days=random.randint(40, 150),
        optimal_temp=round(random.uniform(18, 28), 1)
    )
    crops.append(crop)

# ---------- 4. Товары (семена, удобрения, инсектициды) ----------
print("🧪 Создание товаров...")
products = []  # общий список всех продуктов

# Семена
for i in range(1, 5):  # 4 семени
    seed = Seed.objects.create(
        name=f"Семена {random.choice(crops).name}",
        price_per_unit=random.randint(200, 2000),
        crop=random.choice(crops),
        manufacturer=fake.company(),
        quantity_per_pack=random.choice([100, 250, 500, 1000])
    )
    products.append(seed)

# Удобрения
fertilizer_names = ['Аммиачная селитра', 'Суперфосфат', 'Калийная соль', 'Комплексное NPK', 'Мочевина', 'Нитроаммофоска']
for name in fertilizer_names[:3]:  # 3 удобрения
    fert = Fertilizer.objects.create(
        name=name,
        price_per_unit=random.randint(30, 150),
        type=random.choice(['Азотное', 'Фосфорное', 'Калийное', 'NPK']),
        rate_per_sqmeter=round(random.uniform(20, 60), 1)
    )
    products.append(fert)

# Инсектициды
insect_names = ['Актеллик', 'Децис', 'Фитоверм', 'Карбофос', 'Инта-Вир']
for name in insect_names[:3]:  # 3 инсектицида
    ins = Insecticide.objects.create(
        name=name,
        price_per_unit=random.randint(500, 2000),
        type=random.choice(['Контактный', 'Системный', 'Биологический']),
        rate_per_sqmeter=round(random.uniform(0.5, 3.0), 1)
    )
    products.append(ins)

# ---------- 5. Контрагенты ----------
print("🏢 Создание контрагентов...")
contractors = []
for _ in range(CONTRACTORS_COUNT):
    c_type = random.choice(['supplier', 'buyer'])
    name = fake.company() if c_type == 'supplier' else fake.company() + ' (покупатель)'
    contr = Contractor.objects.create(
        name=name,
        contractor_type=c_type,
        inn=fake.numerify(text='##########'),
        phone=fake.phone_number()
    )
    contractors.append(contr)

# Отдельные списки для удобства
suppliers = [c for c in contractors if c.contractor_type == 'supplier']
buyers = [c for c in contractors if c.contractor_type == 'buyer']
# Если поставщиков или покупателей нет, создаём дополнительно
if not suppliers:
    sup = Contractor.objects.create(name='ООО "Поставка"', contractor_type='supplier', inn='1234567890', phone='+7(999)111-22-33')
    suppliers.append(sup)
if not buyers:
    buy = Contractor.objects.create(name='ООО "Покупатель"', contractor_type='buyer', inn='0987654321', phone='+7(999)222-33-44')
    buyers.append(buy)

# ---------- 6. Закупки (100 записей) ----------
print("📦 Создание закупок...")
start_date = datetime(2024, 1, 1)
end_date = datetime(2024, 6, 30)
for _ in range(PURCHASES_COUNT):
    Purchase.objects.create(
        date=fake.date_between(start_date=start_date, end_date=end_date),
        supplier=random.choice(suppliers),
        product=random.choice(products),
        quantity=random.randint(1, 100)
    )

# ---------- 7. Продажи (100 записей) ----------
print("💰 Создание продаж...")
for _ in range(SALES_COUNT):
    Sale.objects.create(
        date=fake.date_between(start_date=start_date, end_date=end_date),
        buyer=random.choice(buyers),
        crop=random.choice(crops),
        quantity_kg=random.randint(20, 500),
        price_per_kg=round(random.uniform(50, 200), 0)
    )

# ---------- 8. Урожайность (100 записей) ----------
print("🧑‍🌾 Создание записей о сборе урожая...")
for _ in range(HARVESTS_COUNT):
    Harvest.objects.create(
        greenhouse=random.choice(greenhouses),
        crop=random.choice(crops),
        employee=random.choice(employees),
        date=fake.date_between(start_date=start_date, end_date=end_date),
        weight_kg=random.randint(30, 500)
    )

print("✅ Все данные успешно сгенерированы!")
print(f"Сотрудников: {Employee.objects.count()}")
print(f"Теплиц: {Greenhouse.objects.count()}")
print(f"Культур: {Crop.objects.count()}")
print(f"Товаров (семена, удобрения, инсектициды): {Seed.objects.count() + Fertilizer.objects.count() + Insecticide.objects.count()}")
print(f"Контрагентов: {Contractor.objects.count()}")
print(f"Закупок: {Purchase.objects.count()}")
print(f"Продаж: {Sale.objects.count()}")
print(f"Сборов урожая: {Harvest.objects.count()}")
