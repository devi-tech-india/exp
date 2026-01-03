from django.shortcuts import render, redirect
from .models import Expense
from django.db.models import Sum
import matplotlib.pyplot as plt
from django.db.models import Sum
import os
from django.conf import settings
import matplotlib

matplotlib.use("Agg")


def add_expense(request):
    if request.method == "POST":
        Expense.objects.create(
            expense_date=request.POST.get("expense_date"),
            category=request.POST.get("category"),
            amount=request.POST.get("amount"),
            payment_mode=request.POST.get("payment_mode"),
            description=request.POST.get("description"),
        )
        return redirect("add_expense")

    return render(request, "expenses/add_expense.html")


def expense_list(request):
    expenses = Expense.objects.all()
    return render(request, "expenses/expense_list.html", {"expenses": expenses})


def dashboard(request):
    total_expenses = Expense.objects.count()
    total_amount = Expense.objects.aggregate(Sum("amount"))["amount__sum"] or 0

    return render(
        request,
        "expenses/dashboard.html",
        {"total_expenses": total_expenses, "total_amount": total_amount},
    )


import os
import matplotlib

matplotlib.use("Agg")  # FIX for Django + Matplotlib
import matplotlib.pyplot as plt

from django.conf import settings
from django.shortcuts import render
from django.db.models import Sum
from .models import Expense


def expense_analytics(request):
    data = Expense.objects.values("category").annotate(total=Sum("amount"))

    categories = [d["category"] for d in data]
    totals = [d["total"] for d in data]

    plt.figure()
    plt.pie(totals, labels=categories, autopct="%1.1f%%")
    plt.title("Expenses by Category")

    chart_path = os.path.join(settings.MEDIA_ROOT, "category_pie.png")
    os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
    plt.savefig(chart_path)
    plt.close()

    data = Expense.objects.values("payment_mode").annotate(total=Sum("amount"))

    categories = [d["payment_mode"] for d in data]
    totals = [d["total"] for d in data]

    plt.figure()
    plt.pie(totals, labels=categories, autopct="%1.1f%%")
    plt.title("Expenses by payment_mode")

    chart_path = os.path.join(settings.MEDIA_ROOT, "payment_mode.png")
    os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
    plt.savefig(chart_path)
    plt.close()

    return render(
        request,
        "expenses/analytics.html",
        {
            "category_chart": settings.MEDIA_URL + "category_pie.png",
            "payment_chart": settings.MEDIA_URL + "payment_mode.png",
        },
    )


def home(request):
    return render(request, "expenses/home.html")
