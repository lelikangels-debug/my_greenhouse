import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'greenhouse.settings')
django.setup()

from greenhouse_app.models import (
    Employee, Greenhouse, Crop, Seed, Fertilizer,
    Insecticide, Contractor, Purchase, Sale, Harvest
)

def load_data():
    # ----- Сотрудники -----
    emp1 = Employee.objects.create(
        full_name="Petrov Ivan Alekseevich", position="Director",
        hire_date="2020-01-15", salary=80000
    )
    emp2 = Employee.objects.create(
        full_name="Smirnova Olga Viktorovna", position="Chief Agronomist",
        hire_date="2019-03-10", salary=65000
    )
    emp3 = Employee.objects.create(
        full_name="Kuznetsov Dmitry Sergeevich", position="Agronomist",
        hire_date="2021-06-01", salary=50000
    )
    emp4 = Employee.objects.create(
        full_name="Vasilieva Elena Petrovna", position="Accountant",
        hire_date="2018-09-20", salary=55000
    )
    emp5 = Employee.objects.create(
        full_name="Mikhailov Alexey Andreevich", position="Worker",
        hire_date="2022-02-14", salary=35000
    )
    emp6 = Employee.objects.create(
        full_name="Fedorova Natalia Igorevna", position="Worker",
        hire_date="2022-03-01", salary=35000
    )

    # ----- Теплицы -----
    g1 = Greenhouse.objects.create(number="T-1", area=500, cover_type="Polycarbonate", climate_zone="Moderate")
    g2 = Greenhouse.objects.create(number="T-2", area=750, cover_type="Glass", climate_zone="Moderate")
    g3 = Greenhouse.objects.create(number="T-3", area=400, cover_type="Film", climate_zone="Continental")

    # ----- Культуры -----
    c1 = Crop.objects.create(name="Tomato", variety="Bull's Heart", vegetation_days=110, optimal_temp=22)
    c2 = Crop.objects.create(name="Cucumber", variety="Courage", vegetation_days=70, optimal_temp=25)
    c3 = Crop.objects.create(name="Pepper", variety="California Wonder", vegetation_days=120, optimal_temp=24)
    c4 = Crop.objects.create(name="Eggplant", variety="Diamond", vegetation_days=130, optimal_temp=23)
    c5 = Crop.objects.create(name="Greens (dill)", variety="Gribovsky", vegetation_days=40, optimal_temp=20)

    # ----- Семена -----
    seed1 = Seed.objects.create(
        name="Tomato seeds", price_per_unit=1200,
        crop=c1, manufacturer="Agro-Seeds", quantity_per_pack=500
    )
    seed2 = Seed.objects.create(
        name="Cucumber seeds", price_per_unit=850,
        crop=c2, manufacturer="Semko", quantity_per_pack=1000
    )
    seed3 = Seed.objects.create(
        name="Pepper seeds", price_per_unit=1500,
        crop=c3, manufacturer="Gavrish", quantity_per_pack=300
    )
    seed4 = Seed.objects.create(
        name="Eggplant seeds", price_per_unit=980,
        crop=c4, manufacturer="SeDeK", quantity_per_pack=250
    )
    seed5 = Seed.objects.create(
        name="Dill seeds", price_per_unit=320,
        crop=c5, manufacturer="Russian Garden", quantity_per_pack=2000
    )

    # ----- Удобрения -----
    fert1 = Fertilizer.objects.create(
        name="Ammonium nitrate", price_per_unit=45,
        type="Nitrogen", rate_per_sqmeter=30
    )
    fert2 = Fertilizer.objects.create(
        name="Superphosphate", price_per_unit=55,
        type="Phosphorus", rate_per_sqmeter=40
    )
    fert3 = Fertilizer.objects.create(
        name="Potassium salt", price_per_unit=60,
        type="Potassium", rate_per_sqmeter=25
    )
    fert4 = Fertilizer.objects.create(
        name="Complex NPK 15-15-15", price_per_unit=70,
        type="NPK", rate_per_sqmeter=35
    )

    # ----- Инсектициды -----
    ins1 = Insecticide.objects.create(
        name="Actellik", price_per_unit=1200,
        type="Contact", rate_per_sqmeter=1.5
    )
    ins2 = Insecticide.objects.create(
        name="Decis", price_per_unit=950,
        type="Systemic", rate_per_sqmeter=1.0
    )
    ins3 = Insecticide.objects.create(
        name="Fitoverm", price_per_unit=780,
        type="Biological", rate_per_sqmeter=2.0
    )

    # ----- Контрагенты -----
    sup1 = Contractor.objects.create(
        name="LLC AgroPostavka", contractor_type="supplier",
        inn="7701123456", phone="+7(495)123-45-67"
    )
    sup2 = Contractor.objects.create(
        name="IP Semenov A.V.", contractor_type="supplier",
        inn="7702123456", phone="+7(495)234-56-78"
    )
    buyer1 = Contractor.objects.create(
        name="JSC Teplichny Kombinat", contractor_type="buyer",
        inn="7703123456", phone="+7(495)345-67-89"
    )
    buyer2 = Contractor.objects.create(
        name="LLC Ovoshchi-Frukty", contractor_type="buyer",
        inn="7704123456", phone="+7(495)456-78-90"
    )
    buyer3 = Contractor.objects.create(
        name="IP Petrova E.I.", contractor_type="buyer",
        inn="7705123456", phone="+7(495)567-89-01"
    )

    # ----- Закупки -----
    Purchase.objects.create(date="2024-01-20", supplier=sup1, product=seed1, quantity=5)
    Purchase.objects.create(date="2024-01-25", supplier=sup1, product=fert1, quantity=50)
    Purchase.objects.create(date="2024-02-10", supplier=sup2, product=seed2, quantity=8)
    Purchase.objects.create(date="2024-02-15", supplier=sup2, product=ins1, quantity=10)
    Purchase.objects.create(date="2024-03-01", supplier=sup1, product=fert4, quantity=30)
    Purchase.objects.create(date="2024-03-10", supplier=sup2, product=seed3, quantity=4)

    # ----- Продажи -----
    Sale.objects.create(date="2024-05-15", buyer=buyer1, crop=c1, quantity_kg=200, price_per_kg=120)
    Sale.objects.create(date="2024-05-20", buyer=buyer2, crop=c2, quantity_kg=350, price_per_kg=80)
    Sale.objects.create(date="2024-05-25", buyer=buyer3, crop=c1, quantity_kg=150, price_per_kg=125)
    Sale.objects.create(date="2024-06-01", buyer=buyer1, crop=c3, quantity_kg=100, price_per_kg=150)
    Sale.objects.create(date="2024-06-05", buyer=buyer2, crop=c4, quantity_kg=80, price_per_kg=130)
    Sale.objects.create(date="2024-06-10", buyer=buyer3, crop=c2, quantity_kg=200, price_per_kg=85)

    # ----- Сбор урожая -----
    Harvest.objects.create(greenhouse=g1, crop=c1, employee=emp5, date="2024-05-10", weight_kg=120)
    Harvest.objects.create(greenhouse=g1, crop=c1, employee=emp5, date="2024-05-17", weight_kg=110)
    Harvest.objects.create(greenhouse=g2, crop=c2, employee=emp6, date="2024-05-12", weight_kg=200)
    Harvest.objects.create(greenhouse=g2, crop=c2, employee=emp6, date="2024-05-19", weight_kg=180)
    Harvest.objects.create(greenhouse=g3, crop=c3, employee=emp5, date="2024-05-20", weight_kg=70)
    Harvest.objects.create(greenhouse=g1, crop=c4, employee=emp5, date="2024-05-25", weight_kg=60)
    Harvest.objects.create(greenhouse=g3, crop=c5, employee=emp6, date="2024-04-28", weight_kg=30)
    Harvest.objects.create(greenhouse=g2, crop=c1, employee=emp6, date="2024-05-15", weight_kg=100)

    print("All test data successfully loaded!")

if __name__ == "__main__":
    load_data()
