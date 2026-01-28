from django.urls import path
from . import views

app_name = "services"

urlpatterns = [
    # Main services page
    path("", views.services_home, name="home"),
    
    # Dynamic category and service detail routes
    path("category/<slug:category_slug>/", views.category_detail, name="category_detail"),
    path("detail/<slug:service_slug>/", views.service_detail, name="service_detail"),

    # Legacy URLs - Strategy & Consulting
    path("strategy-consulting/", views.strategy_consulting, name="strategy_consulting"),
    path("digital-transformation/", views.digital_transformation, name="digital_transformation"),
    path("business-consulting/", views.business_consulting, name="business_consulting"),
    path("enterprise-architecture/", views.enterprise_architecture, name="enterprise_architecture"),

    # Legacy URLs - Engineering & Development
    path("engineering/", views.engineering, name="engineering"),
    path("software-development/", views.software_development, name="software_development"),
    path("platform-engineering/", views.platform_engineering, name="platform_engineering"),
    path("qa-testing/", views.qa_testing, name="qa_testing"),
    path("devops-engineering/", views.devops_engineering, name="devops_engineering"),

    # Legacy URLs - Cloud Services
    path("cloud-services/", views.cloud_services, name="cloud_services"),
    path("cloud-migration/", views.cloud_migration, name="cloud_migration"),
    path("cloud-native/", views.cloud_native, name="cloud_native"),
    path("cloud-security/", views.cloud_security, name="cloud_security"),

    # Legacy URLs - AI & Data
    path("ai-data/", views.ai_data, name="ai_data"),
    path("machine-learning/", views.machine_learning, name="machine_learning"),
    path("data-engineering/", views.data_engineering, name="data_engineering"),
    path("analytics/", views.analytics, name="analytics"),
    path("automation-rpa/", views.automation_rpa, name="automation_rpa"),

    # Legacy URLs - Cybersecurity
    path("cyber-security/", views.cyber_security, name="cyber_security"),
    path("risk-management/", views.risk_management, name="risk_management"),
    path("threat-detection/", views.threat_detection, name="threat_detection"),
    path("identity-access/", views.identity_access, name="identity_access"),

    # Legacy URLs - Customer Experience & Design
    path("customer-experience/", views.customer_experience, name="customer_experience"),
    path("ux-design/", views.ux_design, name="ux_design"),
    path("product-design/", views.product_design, name="product_design"),
    path("branding/", views.branding, name="branding"),

    # Legacy URLs - Managed Services
    path("managed-services/", views.managed_services, name="managed_services"),
    path("it-support/", views.it_support, name="it_support"),
    path("infrastructure-management/", views.infrastructure_management, name="infrastructure_management"),
    path("application-support/", views.application_support, name="application_support"),

    # Legacy URLs - Emerging Technologies
    path("emerging-tech/", views.emerging_tech, name="emerging_tech"),
    path("blockchain/", views.blockchain, name="blockchain"),
    path("iot/", views.iot, name="iot"),
    path("metaverse/", views.metaverse, name="metaverse"),
    path("robotics/", views.robotics, name="robotics"),
]
