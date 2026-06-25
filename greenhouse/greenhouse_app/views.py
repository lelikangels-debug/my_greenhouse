from django.db.models import Sum, F, ExpressionWrapper, DecimalField, Q
from django.db.models.functions import TruncMonth, ExtractMonth
from django.db.models import Case, When, CharField, Value
from django.shortcuts import render
from django.http import HttpResponse
from .models import Sale, Purchase, Harvest, Crop, Greenhouse, Employee, Contractor

# 1. Выручка по культурам и месяцам
def revenue_by_crop_month(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    crop_id = request.GET.get('crop')
    context = {
        'start_date': start_date,
        'end_date': end_date,
        'crop_id': crop_id,
        'crops': Crop.objects.all().order_by('name'),
    }
    if not start_date or not end_date:
        return render(request, 'revenue_by_crop_month.html', context)

    sales = Sale.objects.filter(date__range=[start_date, end_date])
    if crop_id:
        sales = sales.filter(crop_id=crop_id)

    data = (sales
            .annotate(month=TruncMonth('date'))
            .values('crop__name', 'month')
            .annotate(total_revenue=Sum(ExpressionWrapper(
                F('quantity_kg') * F('price_per_kg'),
                output_field=DecimalField(max_digits=12, decimal_places=2)
            )))
            .order_by('crop__name', 'month')
    )

    report_data = {}
    total_revenue = 0
    for item in data:
        key = item['crop__name']
        if key not in report_data:
            report_data[key] = []
        report_data[key].append({
            'month': item['month'].strftime('%Y-%m'),
            'total': item['total_revenue']
        })
        total_revenue += item['total_revenue']

    context['report_data'] = report_data
    context['total_sum'] = total_revenue
    return render(request, 'revenue_by_crop_month.html', context)


# 2. Затраты по типам товаров и поставщикам
def costs_by_product_type_supplier(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    supplier_id = request.GET.get('supplier')  # фильтр по поставщику
    context = {
        'start_date': start_date,
        'end_date': end_date,
        'supplier_id': supplier_id,
        'suppliers': Contractor.objects.filter(contractor_type='supplier').order_by('name'),
    }
    if not start_date or not end_date:
        return render(request, 'costs_by_type_supplier.html', context)

    purchases = Purchase.objects.filter(date__range=[start_date, end_date])
    if supplier_id:
        purchases = purchases.filter(supplier_id=supplier_id)

    purchases = purchases.annotate(
        product_type=Case(
            When(product__seed__isnull=False, then=Value('Семена')),
            When(product__fertilizer__isnull=False, then=Value('Удобрения')),
            When(product__insecticide__isnull=False, then=Value('Инсектициды')),
            default=Value('Неизвестно'),
            output_field=CharField()
        )
    )
    data = (purchases
            .values('product_type', 'supplier__name')
            .annotate(total_cost=Sum(ExpressionWrapper(
                F('quantity') * F('product__price_per_unit'),
                output_field=DecimalField(max_digits=12, decimal_places=2)
            )))
            .order_by('product_type', 'supplier__name')
    )

    report_data = {}
    total_cost = 0
    for item in data:
        key = item['product_type']
        if key not in report_data:
            report_data[key] = []
        report_data[key].append({
            'supplier': item['supplier__name'],
            'total': item['total_cost']
        })
        total_cost += item['total_cost']

    context['report_data'] = report_data
    context['total_sum'] = total_cost
    return render(request, 'costs_by_type_supplier.html', context)


# 3. Урожайность по теплицам и культурам
def harvest_by_greenhouse_crop(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    crop_id = request.GET.get('crop')  # фильтр по культуре
    context = {
        'start_date': start_date,
        'end_date': end_date,
        'crop_id': crop_id,
        'crops': Crop.objects.all().order_by('name'),
    }
    if not start_date or not end_date:
        return render(request, 'harvest_by_greenhouse_crop.html', context)

    harvests = Harvest.objects.filter(date__range=[start_date, end_date])
    if crop_id:
        harvests = harvests.filter(crop_id=crop_id)

    data = (harvests
            .values('greenhouse__number', 'crop__name')
            .annotate(total_weight=Sum('weight_kg'))
            .order_by('greenhouse__number', 'crop__name')
    )

    report_data = {}
    total_harvest = 0
    for item in data:
        key = item['greenhouse__number']
        if key not in report_data:
            report_data[key] = []
        report_data[key].append({
            'crop': item['crop__name'],
            'total_weight': item['total_weight']
        })
        total_harvest += item['total_weight']

    context['report_data'] = report_data
    context['total_sum'] = total_harvest
    return render(request, 'harvest_by_greenhouse_crop.html', context)


# 4. Эффективность сотрудников (сбор урожая)
def harvest_by_employee_crop(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    context = {'start_date': start_date, 'end_date': end_date}
    if not start_date or not end_date:
        return render(request, 'report_form.html', context)

    harvests = Harvest.objects.filter(date__range=[start_date, end_date])
    data = (harvests
            .values('employee__full_name', 'crop__name')
            .annotate(total_weight=Sum('weight_kg'))
            .order_by('employee__full_name', 'crop__name')
    )
    report_data = {}
    for item in data:
        key = item['employee__full_name']
        if key not in report_data:
            report_data[key] = []
        report_data[key].append({
            'crop': item['crop__name'],
            'total_weight': item['total_weight']
        })
    context['report_data'] = report_data
    return render(request, 'harvest_by_employee_crop.html', context)

def profit_report(request):
    """Расчёт прибыли за период (выручка - затраты на закупки)"""
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    context = {'start_date': start_date, 'end_date': end_date}

    if not start_date or not end_date:
        return render(request, 'report_form.html', context)

    sales = Sale.objects.filter(date__range=[start_date, end_date])
    revenue = sales.aggregate(
        total=Sum(ExpressionWrapper(F('quantity_kg') * F('price_per_kg'),
                                    output_field=DecimalField(max_digits=12, decimal_places=2)))
    )['total'] or Decimal('0.00')

    purchases = Purchase.objects.filter(date__range=[start_date, end_date])
    costs = purchases.aggregate(
        total=Sum(ExpressionWrapper(F('quantity') * F('product__price_per_unit'),
                                    output_field=DecimalField(max_digits=12, decimal_places=2)))
    )['total'] or Decimal('0.00')

    profit = revenue - costs
    context.update({
        'revenue': revenue,
        'costs': costs,
        'profit': profit,
    })
    return render(request, 'profit_report.html', context)

def crop_sales_report(request):
    """Отчёт по объёму реализации по культурам за период"""
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    context = {'start_date': start_date, 'end_date': end_date}

    if not start_date or not end_date:
        return render(request, 'report_form.html', context)

    sales = Sale.objects.filter(date__range=[start_date, end_date])
    report_data = sales.values('crop__name').annotate(
        total_kg=Sum('quantity_kg'),
        total_amount=Sum(ExpressionWrapper(F('quantity_kg') * F('price_per_kg'),
                                           output_field=DecimalField(max_digits=12, decimal_places=2)))
    ).order_by('-total_amount')

    context['data'] = report_data
    return render(request, 'crop_sales_report.html', context)

def salary_report(request):
    """Расчёт зарплаты сотрудников с учётом премии (упрощённо)"""
    employees = Employee.objects.all()
    salary_data = []
    for emp in employees:
        bonus = emp.salary * Decimal('0.1')
        total = emp.salary + bonus
        salary_data.append({
            'employee': emp.full_name,
            'position': emp.position,
            'salary': emp.salary,
            'bonus': bonus,
            'total': total,
        })
    return render(request, 'salary_report.html', {'data': salary_data})
