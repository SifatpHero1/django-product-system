import openpyxl
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product
from django.core.paginator import Paginator
from django.db.models import Q

def upload_and_drafts(request):
    if request.method == "POST" and request.FILES.get('excel_file'):
        excel_file = request.FILES['excel_file']
        wb = openpyxl.load_workbook(excel_file)
        sheet = wb.active
        
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if not row[0]: continue
            Product.objects.update_or_create(
                product_id=row[0],
                defaults={
                    'name': row[1],
                    'category': row[2],
                    'price': row[3],
                    'quantity': row[3],
                    'status': 'Draft'
                }
            )
        messages.success(request, "Excel uploaded and products set to Draft!")
        return redirect('upload_and_drafts')

    draft_list = Product.objects.filter(status='Draft').order_by('-last_updated')
    paginator = Paginator(draft_list, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'products/drafts.html', {'drafts': page_obj})

def approve_product(request, pk):
    if request.method == "POST":
        product = get_object_or_404(Product, pk=pk)
        product.status = 'Approved'
        product.save()
        messages.success(request, f"Product {product.product_id} Approved!")
    return redirect('upload_and_drafts')

def approved_products(request):
    query = request.GET.get('q')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    per_page = request.GET.get('per_page') or 10
    
    products = Product.objects.filter(status='Approved').order_by('-last_updated')

    if query:
        products = products.filter(Q(name__icontains=query) | Q(category__icontains=query))
    if start_date and end_date:
        products = products.filter(last_updated__date__range=[start_date, end_date])

    paginator = Paginator(products, per_page)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'products/approved.html', {'products': page_obj})