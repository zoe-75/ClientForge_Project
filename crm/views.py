from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Client
from .forms import ClientForm


@login_required
def home(request):
    return render(request, "home.html")


@login_required
def client_list(request):
    clients = Client.objects.filter(user=request.user)
    return render(request, "crm/client_list.html", {"clients": clients})


@login_required
def client_create(request):
    form = ClientForm()

    if request.method == "POST":
        form = ClientForm(request.POST)

        if form.is_valid():
            client = form.save(commit=False)
            client.user = request.user
            client.save()
            return redirect("client_list")

    return render(request, "crm/client_form.html", {"form": form})


@login_required
def client_detail(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)
    return render(request, "crm/client_detail.html", {"client": client})

@login_required
def client_update(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)
    form = ClientForm(instance=client)

    if request.method == "POST":
        form = ClientForm(request.POST, instance=client)

        if form.is_valid():
            form.save()
            return redirect("client_detail", pk=client.pk)

    return render(request, "crm/client_form.html", {"form": form})

@login_required
def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)

    if request.method == "POST":
        client.delete()
        return redirect("client_list")

    return render(request, "crm/client_delete.html", {"client": client})