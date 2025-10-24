{
    'name': "Quản lý Nhân viên",
    'version': '18.0.1.0.0',
    'summary': 'Module quản lý nhân viên và hợp đồng lao động với phân quyền chi tiết.',
    'description': """
        Module này bao gồm các chức năng:
        - Quản lý hồ sơ nhân viên
        - Quản lý hợp đồng lao động
        - Tính toán lương và phúc lợi
        - Phân quyền cho Giám đốc và Nhân viên
        - Tự động tạo User khi tạo nhân viên
        - Giám đốc có thể cấp quyền và reset password
    """,
    'author': "Your Company",
    'category': 'Human Resources',
    'depends': ['base', 'hr', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/employee_sequence.xml',
        'data/contribution_type_data.xml',  # ← Thêm dòng này
        'views/reset_password_wizard_views.xml',
        'views/contract_renew_wizard_views.xml',
        'views/contract_views.xml',
        'views/employee_views.xml',
        'views/menu_views.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}