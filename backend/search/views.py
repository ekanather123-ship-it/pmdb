from django.shortcuts import render
from normalization.models import NormalizedRecord
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required, user_passes_test

def is_viewer_or_above(user):
    return user.is_authenticated and user.role in ["viewer", "operator", "admin"]

@login_required
@user_passes_test(is_viewer_or_above)
def search_view(request):
    # if request.user.role != "Viewer" and not request.user.is_superuser:
    #     return HttpResponseForbidden("You are not allowed to view this page")

    query = request.GET.get("q", "").strip()

    records = NormalizedRecord.objects.filter(
        is_valid=True,
        customer__isnull=False
    ).select_related("customer")

    if query:
        records = records.filter(
            Q(customer__name__icontains=query) |
            Q(phone__icontains=query) |
            Q(email__icontains=query) |
            Q(project_name__icontains=query) |
            Q(unit_number__icontains=query)
        )

    records = records.order_by("customer__name")[:200]

    return render(
        request,
        "search/search.html",
        {
            "records": records,
            "query": query
        }
    )