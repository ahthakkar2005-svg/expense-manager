# expenses/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponseForbidden

from .models import Expense
from .forms import ExpenseForm

class DashboardView(LoginRequiredMixin, ListView):
    model = Expense
    template_name = 'expenses/dashboard.html'
    context_object_name = 'expenses'

    def get_queryset(self):
        # Show only the logged-in user's expenses
        return Expense.objects.filter(employee=self.request.user).order_by('-created_at')

class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    template_name = 'expenses/expense_form.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        # Assign the current user as the employee
        expense = form.save(commit=False)
        expense.employee = self.request.user
        
        # Assign to the employee's manager for approval
        if self.request.user.manager:
            expense.current_approver = self.request.user.manager
        
        expense.save()
        return super().form_valid(form)

def approvals_inbox(request):
    if not request.user.is_authenticated or request.user.role not in ['MANAGER', 'ADMIN']:
        return HttpResponseForbidden("You are not authorized to view this page.")
    
    pending_expenses = Expense.objects.filter(current_approver=request.user, status='PENDING')
    context = {
        'pending_expenses': pending_expenses
    }
    return render(request, 'expenses/approvals_inbox.html', context)

def process_approval(request, expense_id, action):
    if not request.user.is_authenticated or request.user.role not in ['MANAGER', 'ADMIN']:
         return HttpResponseForbidden()

    expense = get_object_or_404(Expense, id=expense_id, current_approver=request.user)

    if action == 'approve':
        expense.status = 'APPROVED'
        expense.current_approver = None # Cleared from inbox
    elif action == 'reject':
        expense.status = 'REJECTED'
        expense.current_approver = None # Cleared from inbox
    
    expense.save()
    return redirect('approvals_inbox')