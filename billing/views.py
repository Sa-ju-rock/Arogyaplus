from django.shortcuts import render, redirect, get_object_or_404
from .models import Billing
from .forms import BillingForm

def bill_list(request):
    bills = Billing.objects.select_related('patient', 'doctor').all()
    return render(request, "billing/bill_list.html", {"bills": bills})

def add_bill(request):
    if request.method == "POST":
        form = BillingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("bill_list")
    else:
        form = BillingForm()
    return render(request, "billing/bill_form.html", {"form": form, "title": "Generate New Bill"})

def edit_bill(request, pk):
    bill = get_object_or_404(Billing, pk=pk)
    if request.method == "POST":
        form = BillingForm(request.POST, instance=bill)
        if form.is_valid():
            form.save()
            return redirect("bill_list")
    else:
        form = BillingForm(instance=bill)
    return render(request, "billing/bill_form.html", {"form": form, "title": "Edit Billing Details"})

def view_bill_detail(request, pk):
    bill = get_object_or_404(Billing.objects.select_related('patient', 'doctor'), pk=pk)
    parsed_items, calculated_total = bill.get_parsed_medicines()
    return render(request, "billing/bill_detail.html", {
        "bill": bill,
        "parsed_items": parsed_items,
        "calculated_total": calculated_total,
    })

def delete_bill(request, pk):
    bill = get_object_or_404(Billing, pk=pk)
    bill.delete()
    return redirect("bill_list")