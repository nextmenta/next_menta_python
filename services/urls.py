from django.urls import path
from . import views

app_name = "services"

urlpatterns = [
    path("", views.services_home, name="home"),

    # Strategy & Consulting
    path("strategy-consulting/", views.strategy_consulting, name="strategy_consulting"),
    path("digital-transformation/", views.digital_transformation, name="digital_transformation"),
    path("business-consulting/", views.business_consulting, name="business_consulting"),
    path("enterprise-architecture/", views.enterprise_architecture, name="enterprise_architecture"),

    # Engineering & Development
    path("engineering/", views.engineering, name="engineering"),
    path("software-development/", views.software_development, name="software_development"),
    path("platform-engineering/", views.platform_engineering, name="platform_engineering"),
    path("qa-testing/", views.qa_testing, name="qa_testing"),
    path("devops-engineering/", views.devops_engineering, name="devops_engineering"),

    # Cloud Services
    path("cloud-services/", views.cloud_services, name="cloud_services"),
    path("cloud-migration/", views.cloud_migration, name="cloud_migration"),
    path("cloud-native/", views.cloud_native, name="cloud_native"),
    path("cloud-security/", views.cloud_security, name="cloud_security"),

    # AI & Data
    path("ai-data/", views.ai_data, name="ai_data"),
    path("machine-learning/", views.machine_learning, name="machine_learning"),
    path("data-engineering/", views.data_engineering, name="data_engineering"),
    path("analytics/", views.analytics, name="analytics"),
    path("automation-rpa/", views.automation_rpa, name="automation_rpa"),

    # Cybersecurity
    path("cyber-security/", views.cyber_security, name="cyber_security"),
    path("risk-management/", views.risk_management, name="risk_management"),
    path("threat-detection/", views.threat_detection, name="threat_detection"),
    path("identity-access/", views.identity_access, name="identity_access"),

    # Customer Experience & Design
    path("customer-experience/", views.customer_experience, name="customer_experience"),
    path("ux-design/", views.ux_design, name="ux_design"),
    path("product-design/", views.product_design, name="product_design"),
    path("branding/", views.branding, name="branding"),

    # Managed Services
    path("managed-services/", views.managed_services, name="managed_services"),
    path("it-support/", views.it_support, name="it_support"),
    path("infrastructure-management/", views.infrastructure_management, name="infrastructure_management"),
    path("application-support/", views.application_support, name="application_support"),

    # Emerging Technologies
    path("emerging-tech/", views.emerging_tech, name="emerging_tech"),
    path("blockchain/", views.blockchain, name="blockchain"),
    path("iot/", views.iot, name="iot"),
    path("metaverse/", views.metaverse, name="metaverse"),
    path("robotics/", views.robotics, name="robotics"),
]
