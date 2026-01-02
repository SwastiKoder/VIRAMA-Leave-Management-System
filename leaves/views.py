from django.http import HttpResponse
from django.shortcuts import redirect, render
from .forms import LeaveForm
from django.contrib.auth.decorators import login_required
from .models import Leave


# Create your views here.
def home(request):
    context = {"is_admin": request.user.is_superuser}
    return render(request, "home.html", context)


@login_required
def apply_leave(request):
    if request.method == "POST":
        form = LeaveForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.user = request.user
            leave.save()
            return redirect("/")
    else:
        form = LeaveForm()
    return render(request, "apply_leave.html", {"form": form})


@login_required
def view_leaves(request):
    if request.user.is_superuser:
        leaves = Leave.objects.all().order_by("-applied_on")
    else:
        leaves = Leave.objects.filter(user=request.user).order_by("-applied_on")
    return render(request, "view_leaves.html", {"leaves": leaves})


@login_required
def approve_leave(request, leave_id):
    if request.user.is_superuser:
        leave = Leave.objects.get(id=leave_id)
        leave.status = "Approved"
        leave.delete()
    return redirect("/leaves/")


@login_required
def reject_leave(request, leave_id):
    if request.user.is_superuser:
        leave = Leave.objects.get(id=leave_id)
        leave.status = "Rejected"
        leave.delete()
    return redirect("/leaves/")
