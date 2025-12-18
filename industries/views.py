from django.shortcuts import render

# Main
def industries_home(request):
    return render(request, 'industries/industries_home.html')

# Consumer & Retail
def consumer(request):
    return render(request, 'industries/consumer.html')

def retail(request):
    return render(request, 'industries/retail.html')

def ecommerce(request):
    return render(request, 'industries/ecommerce.html')

# Financial Services
def financial_services(request):
    return render(request, 'industries/financial_services.html')

def banking(request):
    return render(request, 'industries/banking.html')

def insurance(request):
    return render(request, 'industries/insurance.html')

# Healthcare
def healthcare(request):
    return render(request, 'industries/healthcare.html')

def life_sciences(request):
    return render(request, 'industries/life_sciences.html')

def pharmaceuticals(request):
    return render(request, 'industries/pharmaceuticals.html')

# Telecom & Media
def telecom_media(request):
    return render(request, 'industries/telecom_media.html')

def media_entertainment(request):
    return render(request, 'industries/media_entertainment.html')

def gaming_esports(request):
    return render(request, 'industries/gaming_esports.html')

# Manufacturing
def manufacturing(request):
    return render(request, 'industries/manufacturing.html')

def automotive(request):
    return render(request, 'industries/automotive.html')

def aerospace(request):
    return render(request, 'industries/aerospace.html')

def industrial_iot(request):
    return render(request, 'industries/industrial_iot.html')

# Energy
def energy(request):
    return render(request, 'industries/energy.html')

def utilities(request):
    return render(request, 'industries/utilities.html')

def sustainability(request):
    return render(request, 'industries/sustainability.html')

# Travel & Transportation
def travel_hospitality(request):
    return render(request, 'industries/travel_hospitality.html')

def transportation(request):
    return render(request, 'industries/transportation.html')

def logistics_supply_chain(request):
    return render(request, 'industries/logistics_supply_chain.html')

# Public Sector
def public_sector(request):
    return render(request, 'industries/public_sector.html')

def government(request):
    return render(request, 'industries/government.html')

def education(request):
    return render(request, 'industries/education.html')

# Tech
def software_hightech(request):
    return render(request, 'industries/software_hightech.html')

def electronics(request):
    return render(request, 'industries/electronics.html')

def saas(request):
    return render(request, 'industries/saas.html')

# Real Estate & Construction
def real_estate(request):
    return render(request, 'industries/real_estate.html')

def construction(request):
    return render(request, 'industries/construction.html')

# Agriculture & Food
def agriculture(request):
    return render(request, 'industries/agriculture.html')

def food_beverage(request):
    return render(request, 'industries/food_beverage.html')

def cpg(request):
    return render(request, 'industries/cpg.html')

# Other
def nonprofit(request):
    return render(request, 'industries/nonprofit.html')
