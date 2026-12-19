from django.shortcuts import render, redirect
from .models import Transaction
from django.db.models import Sum

def ajouter_transaction(request):
    if request.method == "POST":
        type_transaction = request.POST.get("type")
        description = request.POST.get("description")
        montant = request.POST.get("montant")
        Transaction.objects.create(type=type_transaction, description=description,montant=montant)
        return redirect("/")
    transactions = Transaction.objects.all().order_by("-date")
    recettes_total = Transaction.objects.filter(type="RECETTE").aggregate(total=Sum("montant"))["total"] or 0
    depenses_total = Transaction.objects.filter(type="DEPENSE").aggregate(total=Sum("montant"))["total"] or 0
    solde = recettes_total - depenses_total
    return render(request, "accueil.html",{"transactions" : transactions,"recettes_total": recettes_total,"depenses_total": depenses_total,"solde": solde})


# Create your views here.
