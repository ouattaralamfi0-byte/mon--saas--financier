from decimal import Decimal, InvalidOperation
from django.shortcuts import render, redirect, get_object_or_404
from .models import Transaction
from django.db.models import Sum
from django.contrib.auth.decorators import login_required
@login_required

def ajouter_transaction(request):
    erreur = None

    if request.method == "POST":
        type_transaction = request.POST.get("type")
        description = request.POST.get("description")
        montant = request. POST.get("montant")
        try:
             montant = Decimal(montant)
             if montant <=0:
                 raise InvalidOperation
             Transaction.objects.create(type=type_transaction,description=description,montant=montant, user=request.user)
             return redirect("/")
        except(InvalidOperation,TypeError):
            erreur = "veuillez saisir un montant valide et supérieur à zéro."



             
        
        
    transactions = Transaction.objects.filter(user=request.user).order_by("-date")
    recettes_total = Transaction.objects.filter(user=request.user, type="RECETTE").aggregate(total=Sum("montant"))["total"] or 0
    depenses_total = Transaction.objects.filter(user=request.user, type="DEPENSE").aggregate(total=Sum("montant"))["total"] or 0
    solde = recettes_total - depenses_total
    return render(request,  "accueil.html",{ "erreur": erreur,"transactions" : transactions,"recettes_total": recettes_total,"depenses_total": depenses_total,"solde": solde})
@login_required
def supprimer_transaction(request, id):
    transaction = get_object_or_404(Transaction, id=id, user=request.user)
    transaction.delete()
    return redirect("/")


# Create your views here.
