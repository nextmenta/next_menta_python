from django.urls import path
from . import views

app_name = "industries"

urlpatterns = [

    # Home
    path("", views.industries_home, name="home"),

    # Consumer & Retail
    path("consumer/", views.consumer, name="consumer"),
    path("retail/", views.retail, name="retail"),
    path("ecommerce/", views.ecommerce, name="ecommerce"),

    # Financial Sector
    path("financial-services/", views.financial_services, name="financial_services"),
    path("banking/", views.banking, name="banking"),
    path("insurance/", views.insurance, name="insurance"),

    # Healthcare & Life Sciences
    path("healthcare/", views.healthcare, name="healthcare"),
    path("life-sciences/", views.life_sciences, name="life_sciences"),
    path("pharmaceuticals/", views.pharmaceuticals, name="pharmaceuticals"),

    # Telecom, Media & Entertainment
    path("telecom-media/", views.telecom_media, name="telecom_media"),
    path("media-entertainment/", views.media_entertainment, name="media_entertainment"),
    path("gaming-esports/", views.gaming_esports, name="gaming_esports"),

    # Manufacturing & Industrial
    path("manufacturing/", views.manufacturing, name="manufacturing"),
    path("automotive/", views.automotive, name="automotive"),
    path("aerospace/", views.aerospace, name="aerospace"),
    path("industrial-iot/", views.industrial_iot, name="industrial_iot"),

    # Energy & Sustainability
    path("energy/", views.energy, name="energy"),
    path("utilities/", views.utilities, name="utilities"),
    path("sustainability/", views.sustainability, name="sustainability"),

    # Travel, Transport & Logistics
    path("travel-hospitality/", views.travel_hospitality, name="travel_hospitality"),
    path("transportation/", views.transportation, name="transportation"),
    path("logistics-supply-chain/", views.logistics_supply_chain, name="logistics_supply_chain"),

    # Public Sector & Education
    path("public-sector/", views.public_sector, name="public_sector"),
    path("government/", views.government, name="government"),
    path("education/", views.education, name="education"),

    # Technology & High-Tech
    path("software-hightech/", views.software_hightech, name="software_hightech"),
    path("electronics/", views.electronics, name="electronics"),
    path("saas/", views.saas, name="saas"),

    # Real Estate & Construction
    path("real-estate/", views.real_estate, name="real_estate"),
    path("construction/", views.construction, name="construction"),

    # Food, Agriculture & CPG
    path("agriculture/", views.agriculture, name="agriculture"),
    path("food-beverage/", views.food_beverage, name="food_beverage"),
    path("cpg/", views.cpg, name="cpg"),

    # Nonprofit & NGOs
    path("nonprofit/", views.nonprofit, name="nonprofit"),
]
