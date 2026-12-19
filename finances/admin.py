from django.contrib import admin
from  .models import Transaction
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("type","description","montant","date")
    list_filter = ("type","date")
    
    
    


# Register your models here.
