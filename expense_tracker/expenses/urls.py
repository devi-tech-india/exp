from django.urls import path
from .views import add_expense, expense_list, dashboard, expense_analytics, home
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("add/", add_expense, name="add_expense"),
    path("list/", expense_list, name="expense_list"),
    path("dashboard/", dashboard, name="dashboard"),
    path("analytics/", expense_analytics, name="analytics"),
    path("/", home, name="home_page"),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
