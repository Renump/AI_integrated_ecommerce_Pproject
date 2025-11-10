# from django.contrib import admin
# from .models import Product, Category, User_Admin


# class AdminProduct(admin.ModelAdmin):
# 	# Fields to show in the admin changelist
# 	list_display = ('id', 'name', 'price', 'category', 'description')
# 	# Show a large number per page so the changelist effectively shows all products
# 	# Adjust this number if you have a very large dataset to avoid performance issues
# 	list_per_page = 10000


# admin.site.register(Product, AdminProduct)
# admin.site.register(Category)

# # Register custom user model so you can manage users via admin (optional)
# try:
# 	admin.site.register(User_Admin)
# except admin.sites.AlreadyRegistered:
# 	pass
