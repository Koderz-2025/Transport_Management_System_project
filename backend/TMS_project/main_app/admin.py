from django.contrib import admin
from .models import (
    UserProfile,
    Driver,
    Fuel,
    Toll,
    Vehicle,
    Trip,
    LRBilty,
    EWayBill,
    FinanceTransaction,
    Vendor,
    Inventory,
    Tracking,
    SystemSetting,
)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)
    search_fields = ('user__username', 'user__email')

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('driver_id', 'name', 'license', 'phone', 'jobType', 'status')
    list_filter = ('status', 'jobType', 'state')
    search_fields = ('name', 'license', 'phone', 'aadhar')

@admin.register(Fuel)
class FuelAdmin(admin.ModelAdmin):
    list_display = ('fuel_id', 'vehicle', 'litres', 'price_per_litre', 'date')
    list_filter = ('date', 'vehicle')
    search_fields = ('vehicle__vehicle_number',)

@admin.register(Toll)
class TollAdmin(admin.ModelAdmin):
    list_display = ('toll_id', 'vehicle', 'toll_name', 'amount', 'date')
    list_filter = ('date', 'vehicle')
    search_fields = ('toll_name', 'vehicle__vehicle_number')

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('vehicle_id', 'vehicle_number', 'make', 'model', 'driver', 'status')
    list_filter = ('status', 'make')
    search_fields = ('vehicle_number', 'make', 'model')

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('trip_id', 'vehicle', 'driver', 'start_location', 'end_location', 'status', 'start_time')
    list_filter = ('status', 'start_time')
    search_fields = ('start_location', 'end_location', 'vehicle__vehicle_number', 'driver__name')

@admin.register(LRBilty)
class LRBiltyAdmin(admin.ModelAdmin):
    list_display = ('lr_id', 'lr_number', 'consignor', 'consignee', 'vehicle', 'status', 'date')
    list_filter = ('status', 'date')
    search_fields = ('lr_number', 'consignor', 'consignee', 'eway_bill')

@admin.register(EWayBill)
class EWayBillAdmin(admin.ModelAdmin):
    list_display = ('eway_id', 'invoice_number', 'supplier_name', 'buyer_name', 'vehicle', 'status', 'added_date')
    list_filter = ('status', 'added_date')
    search_fields = ('invoice_number', 'supplier_name', 'buyer_name', 'vehicle__vehicle_number')

@admin.register(FinanceTransaction)
class FinanceTransactionAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'date', 'type', 'amount', 'status', 'category')
    list_filter = ('type', 'status', 'category', 'date')
    search_fields = ('description', 'category')

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ('vendor_id', 'name', 'service_type', 'phone', 'status')
    list_filter = ('status', 'service_type')
    search_fields = ('name', 'contact_person', 'phone', 'email')

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ('item_id', 'name', 'category', 'quantity', 'unit_price', 'status')
    list_filter = ('status', 'category')
    search_fields = ('name', 'category')

@admin.register(Tracking)
class TrackingAdmin(admin.ModelAdmin):
    list_display = ('tracking_id', 'vehicle', 'current_location', 'speed', 'status', 'timestamp')
    list_filter = ('status', 'timestamp')
    search_fields = ('vehicle__vehicle_number', 'current_location')

@admin.register(SystemSetting)
class SystemSettingAdmin(admin.ModelAdmin):
    list_display = ('setting_id', 'key', 'value', 'updated_date')
    search_fields = ('key', 'description')

