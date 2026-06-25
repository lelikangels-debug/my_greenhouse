from django.db import models
class Employee(models.Model):
    full_name = models.CharField(max_length=100, verbose_name="ФИО")
    position = models.CharField(max_length=50, verbose_name="Должность")
    hire_date = models.DateField(verbose_name="Дата приёма")
    salary = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Оклад")

    def __str__(self):
        return self.full_name
class Greenhouse(models.Model):
    number = models.CharField(max_length=10, unique=True, verbose_name="Номер")
    area = models.IntegerField(verbose_name="Площадь, м²")
    cover_type = models.CharField(max_length=30, verbose_name="Тип покрытия")
    climate_zone = models.CharField(max_length=30, verbose_name="Климатическая зона")

    def __str__(self):
        return self.number
class Crop(models.Model):
    name = models.CharField(max_length=50, verbose_name="Название")
    variety = models.CharField(max_length=50, verbose_name="Сорт")
    vegetation_days = models.IntegerField(verbose_name="Период вегетации (дней)")
    optimal_temp = models.FloatField(verbose_name="Оптимальная температура (°C)")

    def __str__(self):
        return f"{self.name} ({self.variety})"
# ---- БАЗОВАЯ СУЩНОСТЬ ДЛЯ РЕЛИЦИОННОЙ ЦЕЛОСТНОСТИ ----
class Product(models.Model):
    """Базовая модель (НЕ абстрактная), создающая таблицу в БД"""
    name = models.CharField(max_length=100, verbose_name="Наименование")
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за единицу")

    def __str__(self):
        return self.name
class Seed(Product):
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE, verbose_name="Культура")
    manufacturer = models.CharField(max_length=50, verbose_name="Производитель")
    quantity_per_pack = models.IntegerField(verbose_name="Количество в упаковке")
class Fertilizer(Product):
    type = models.CharField(max_length=30, verbose_name="Тип")
    rate_per_sqmeter = models.FloatField(verbose_name="Норма внесения (г/м²)")
class Insecticide(Product):
    type = models.CharField(max_length=30, verbose_name="Тип")
    rate_per_sqmeter = models.FloatField(verbose_name="Норма расхода (мл/м²)")
class Contractor(models.Model):
    TYPE_CHOICES = [('supplier', 'Поставщик'), ('buyer', 'Покупатель')]
    name = models.CharField(max_length=100, verbose_name="Название")
    contractor_type = models.CharField(max_length=20, choices=[('supplier', 'Поставщик'), ('buyer', 'Покупатель')], verbose_name="Тип")
    inn = models.CharField(max_length=12, verbose_name="ИНН")
    phone = models.CharField(max_length=20, verbose_name="Телефон")

    def __str__(self):
        return self.name
class Purchase(models.Model):
    date = models.DateField(verbose_name="Дата")
    supplier = models.ForeignKey(Contractor, on_delete=models.PROTECT, limit_choices_to={'contractor_type': 'supplier'}, verbose_name="Поставщик")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name="Товар") 
    quantity = models.IntegerField(verbose_name="Количество")

    def __str__(self):
        return f"Закупка {self.product.name} от {self.date}"
class Sale(models.Model):
    date = models.DateField(verbose_name="Дата")
    buyer = models.ForeignKey(Contractor, on_delete=models.PROTECT, limit_choices_to={'contractor_type': 'buyer'}, verbose_name="Покупатель")
    crop = models.ForeignKey(Crop, on_delete=models.PROTECT, verbose_name="Культура")
    quantity_kg = models.IntegerField(verbose_name="Количество (кг)")
    price_per_kg = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена реализации (руб./кг)")

    def _str_(self):
        return f"Продажа {self.crop.name} от {self.date}"
class Harvest(models.Model):
    greenhouse = models.ForeignKey(Greenhouse, on_delete=models.PROTECT, verbose_name="Теплица")
    crop = models.ForeignKey(Crop, on_delete=models.PROTECT, verbose_name="Культура")
    employee = models.ForeignKey(Employee, on_delete=models.PROTECT, verbose_name="Сборщик", null=True, blank=True)
    date = models.DateField(verbose_name="Дата сбора")
    weight_kg = models.IntegerField(verbose_name="Собранный вес (кг)")

    def _str_(self):
        return f"Сбор {self.crop.name} в {self.greenhouse.number} ({self.date})"
