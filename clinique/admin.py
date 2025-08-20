from django.contrib import admin
from django.contrib.admin.sites import AdminSite

admin.site.site_header = "Clinique Premium - Administration"
admin.site.site_title = "Clinique Premium Admin"
admin.site.index_title = "Tableau de bord administration"

# Ajout du CSS premium à toutes les pages admin
def custom_admin_css(request):
    from django.conf import settings
    from django.templatetags.static import static
    return {'admin_custom_css': static('css/admin_custom.css')}

admin.site.login_template = "admin/login.html"

# Ajout du CSS via Media dans chaque ModelAdmin
from django.utils.html import format_html

class PremiumAdmin(admin.ModelAdmin):
    class Media:
        css = {'all': ('css/admin_custom.css',)}

# Pour appliquer à tous les modèles, il faut utiliser PremiumAdmin comme base
# ou enregistrer chaque modèle avec PremiumAdmin
