from django.shortcuts import render
from django.http import HttpResponse
from .models import MNOStatistic, DeliveryStatus
import openpyxl
from openpyxl.utils import get_column_letter
from datetime import datetime

def dashboard(request):
    selected_month = request.GET.get("month", "October")

    mno_data = MNOStatistic.objects.filter(month=selected_month)
    delivery_data = DeliveryStatus.objects.filter(month=selected_month)

    context = {
        "selected_month": selected_month,
        "available_months": MNOStatistic.objects.values_list("month", flat=True).distinct(),
        "mno_labels": [m.name for m in mno_data],
        "mno_counts": [m.count for m in mno_data],
        "delivery_labels": [d.status for d in delivery_data],
        "delivery_counts": [d.count for d in delivery_data],
    }
    return render(request, "statts/stats_dashboard.html", context)


def export_excel(request):
    selected_month = request.GET.get("month", "October")
    mno_data = MNOStatistic.objects.filter(month=selected_month)
    delivery_data = DeliveryStatus.objects.filter(month=selected_month)

    wb = openpyxl.Workbook()
    ws1 = wb.active
    ws1.title = f"MNO Statistics - {selected_month}"
    ws1.append(["MNO", "Count", "Month"])
    for m in mno_data:
        ws1.append([m.name, m.count, m.month])

    ws2 = wb.create_sheet(f"Delivery Status - {selected_month}")
    ws2.append(["Status", "Count", "Month"])
    for d in delivery_data:
        ws2.append([d.status, d.count, d.month])

    for ws in wb.worksheets:
        for col in ws.columns:
            ws.column_dimensions[get_column_letter(col[0].column)].width = 20

    filename = f"ZABMA_{selected_month}_Stats_{datetime.now().strftime('%Y%m%d')}.xlsx"
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = f'attachment; filename=\"{filename}\"'
    wb.save(response)
    return response



import io
import pandas as pd
import matplotlib.pyplot as plt
from django.http import HttpResponse
from openpyxl import Workbook

# Optional: replace with your actual model for dynamic data later
def get_monthly_data():
    return {
        "mno_stats": {
            "Econet": 72958,
            "Telecel": 2031,
            "Netone": 11
        },
        "delivery_status": {
            "Delivered": 71385,
            "Unknown": 3551,
            "Pending": 64
        }
    }

def zabma_report(request):
    data = get_monthly_data()
    mno_data = data["mno_stats"]
    delivery_data = data["delivery_status"]

    # Define colors
    mno_colors = ["#2E86DE", "#A569BD", "#58D68D"]
    delivery_colors = ["#28B463", "#5D6D7E", "#E74C3C"]

    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # === MNO Pie Chart ===
    axes[0].pie(
        mno_data.values(),
        labels=mno_data.keys(),
        autopct="%1.1f%%",
        startangle=90,
        colors=mno_colors,
        labeldistance=1.15,
        pctdistance=0.8,
        wedgeprops=dict(width=0.4, edgecolor='w')
    )
    axes[0].set_title("ZABMA OCTOBER MNO STATISTICS", fontsize=13, fontweight='bold')

    # === Delivery Status Pie Chart ===
    axes[1].pie(
        delivery_data.values(),
        labels=delivery_data.keys(),
        autopct=lambda p: f'{p:.1f}%\n({int(p * sum(delivery_data.values()) / 100)})',
        startangle=90,
        colors=delivery_colors,
        labeldistance=1.2,
        pctdistance=0.75,
        wedgeprops=dict(width=0.4, edgecolor='w')
    )
    axes[1].set_title("ZABMA OCTOBER DELIVERY STATUS", fontsize=13, fontweight='bold')

    plt.tight_layout()

    # === Export as PNG ===
    if request.GET.get("export") == "png":
        buf = io.BytesIO()
        plt.savefig(buf, format="png", dpi=200, bbox_inches="tight")
        plt.close(fig)
        buf.seek(0)
        response = HttpResponse(buf.read(), content_type="image/png")
        response["Content-Disposition"] = "attachment; filename=zabma_october_stats.png"
        return response

    # === Export as Excel ===
    elif request.GET.get("export") == "excel":
        wb = Workbook()
        ws1 = wb.active
        ws1.title = "MNO Stats"
        ws1.append(["Network", "Count"])
        for k, v in mno_data.items():
            ws1.append([k, v])

        ws2 = wb.create_sheet("Delivery Status")
        ws2.append(["Status", "Count"])
        for k, v in delivery_data.items():
            ws2.append([k, v])

        excel_buf = io.BytesIO()
        wb.save(excel_buf)
        excel_buf.seek(0)

        response = HttpResponse(excel_buf, content_type="application/vnd.ms-excel")
        response["Content-Disposition"] = "attachment; filename=zabma_october_stats.xlsx"
        return response

    # === Default: Show chart in browser ===
    buf = io.BytesIO()
    plt.savefig(buf, format="png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    buf.seek(0)

    return HttpResponse(buf.read(), content_type="image/png")
