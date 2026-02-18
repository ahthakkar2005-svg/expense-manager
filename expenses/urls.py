# expenses/urls.py

from django.urls import path
from .views import DashboardView, ExpenseCreateView, approvals_inbox, process_approval

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('expense/new/', ExpenseCreateView.as_view(), name='expense_new'),
    path('approvals/', approvals_inbox, name='approvals_inbox'),
    path('approvals/<int:expense_id>/<str:action>/', process_approval, name='process_approval'),
]