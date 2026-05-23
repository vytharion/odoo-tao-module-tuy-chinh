{
    "name": "DX Service Request",
    "version": "19.0.1.0.0",
    "summary": "Quản lý phiếu yêu cầu dịch vụ với state machine 4 bước.",
    "description": """
        Custom module mẫu cho Odoo 19:
        - Model dx.service.request với fields cơ bản + state field.
        - View form, tree, search.
        - Security: access rules + record rules theo company.
        - Menu + action mở list/form.
    """,
    "author": "vytharion",
    "website": "https://odoo.nicedx.com/",
    "category": "Services",
    "license": "LGPL-3",
    "depends": [
        "base",
        "mail",
    ],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "data/service_request_sequence.xml",
        "views/service_request_views.xml",
        "views/service_request_menus.xml",
    ],
    "installable": True,
    "application": True,
    "auto_install": False,
}
