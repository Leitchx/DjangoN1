from django.contrib import admin
# Importe os seus modelos genéricos
from .models import Selecao, Jogadores, Partidas

# Registe os modelos para que apareçam no painel de administração
admin.site.register(Selecao)
admin.site.register(Jogadores)
admin.site.register(Partidas)