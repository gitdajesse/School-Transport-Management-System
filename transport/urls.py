from django.urls import path
from . import views

urlpatterns = [
    # Authentication URLs
    path('', views.index, name = 'index'),
    path('register/', views.register, name = 'register'),
    path('login/', views.login_view, name = 'login'),
    path('logout/', views.logout_view, name = 'logout'),
    path('notification-list/', views.notification_list, name = 'notification_list'),

    # Dashboard URLs
    path('parent-dashboard/', views.parent_dashboard, name = 'parent_dashboard'),
    path('assistant-dashboard/', views.assistant_dashboard, name = 'assistant_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name = 'admin_dashboard'),
    path('system_overview/', views.system_overview, name = 'system_overview'),

    # Student management URLs
    path('manage-system/', views.manage_system, name = 'manage_system'),
    path('students/', views.student_list, name = 'student_list'),
    path('students/detail/<int:student_id>/', views.student_detail, name = 'student_detail'),
    path('students/edit/<int:student_id>/', views.edit_student, name = 'edit_student'),
    path('students/deactivate/<int:student_id>/', views.deactivate_student, name = 'deactivate_student'),
    path('students/reactivate/<int:student_id>/', views.reactivate_student, name = 'reactivate_student'),

    # Bus management URLs
    path('buses/', views.bus_list, name = 'bus_list'),
    path('buses/edit/<int:bus_id>/', views.edit_bus, name = 'edit_bus'),
    path('buses/deactivate/<int:bus_id>/', views.deactivate_bus, name = 'deactivate_bus'),
    path('buses/reactivate/<int:bus_id>/', views.reactivate_bus, name = 'reactivate_bus'),
    path('buses/detail/<int:bus_id>/', views.bus_detail, name = 'bus_detail'),

    # Route management URLs
    path('routes/', views.route_list, name = 'route_list'),
    path('routes/detail/<int:route_id>/', views.route_detail, name = 'route_detail'),
    path('routes/edit/<int:route_id>/', views.edit_route, name = 'edit_route'),
    path('routes/deactivate/<int:route_id>/', views.deactivate_route, name = 'deactivate_route'),
    path('routes/reactivate/<int:route_id>/', views.reactivate_route, name = 'reactivate_route'),

    # Stop management URLs
    path('routes/add-stop/<int:route_id>/', views.add_stop, name = 'add_stop'),
    path('stops/edit/<int:stop_id>/', views.edit_stop, name = 'edit_stop'),
    path('stops/delete/<int:stop_id>/', views.delete_stop, name = 'delete_stop'),

    # Notification management URLs
    path('notifications/', views.parent_notifications, name = 'parent_notifications'),
    path('notifications/detail/<int:notification_id>/', views.notification_detail, name = 'notification_detail'),
    path('notifications/mark-all-read/', views.mark_all_notifications_read, name = 'mark_all_notifications_read'),
    path('notifications/mark-read/<int:notification_id>/', views.mark_notification_read, name = 'mark_notification_read'),
    path('notifications/delete/<int:notification_id>/', views.delete_notification, name = 'delete_notification'),
    path('notifications/delete-all-read/', views.delete_all_read_notifications, name = 'delete_all_read_notifications'),
    path('notifications/badge-count/', views.notification_badge_count, name = 'notification_badge_count'),
    path('notifications/preferences/', views.notifications_preferences, name = 'notifications_preferences'),

    # Attendance management URLs
    path('manage-attendance/', views.manage_attendance, name = 'manage_attendance'),
    path('attendance/assistant/', views.assistant_attendance, name = 'assistant_attendance'),
    path('attendance/mark/', views.mark_attendance, name = 'mark_attendance'),
    path('attendance/reset/', views.reset_attendance, name = 'reset_attendance'),
    path('manage-payment/', views.manage_payment, name = 'manage_payment'),
    path('attendance/parent/', views.parent_attendance, name = 'parent_attendance'),
    path('attendance/admin/', views.admin_attendance_dashboard, name = 'admin_attendance_dashboard'),
    path('attendance/history/<int:student_id>/', views.student_attendance_history, name = 'student_attendance_history'),
    path('attendance/detail/<int:attendance_id>/', views.attendance_detail, name = 'attendance_detail'),
    path('attendance/reports/', views.attendance_reports, name = 'attendance_reports'),
    path('attendance/edit/<int:attendance_id>/', views.edit_attendance, name = 'edit_attendance'),

    # Parent Management URLs
    path('parents/', views.parent_list, name = 'parent_list'),
    path('parents/detail/<int:parent_id>/', views.parent_detail, name = 'parent_detail'),
    path('parents/edit/<int:parent_id>/', views.edit_parent, name = 'edit_parent'),
    path('parents/deactivate/<int:parent_id>/', views.deactivate_parent, name = 'deactivate_parent'),
    path('parents/reactivate/<int:parent_id>/', views.reactivate_parent, name = 'reactivate_parent'),

    # Assistant Management URLs
    path('assistants/', views.assistant_list, name = 'assistant_list'),
    path('assistants/details/<int:assistant_id>/', views.assistant_detail, name = 'assistant_detail'),
    path('assistants/edit/<int:assistant_id>/', views.edit_assistant, name = 'edit_assistant'),
    path('assistants/deactivate/<int:assistant_id>/', views.deactivate_assistant, name = 'deactivate_assistant'),
    path('assistants/reactivate/<int:assistant_id>/', views.reactivate_assistant, name = 'reactivate_assistant'),

    # Parent fee URLs
    path('fees/', views.parent_fee_dashboard, name = 'parent_fee_dashboard'),
    path('fees/detail/<int:fee_id>/', views.fee_detail, name = 'fee_detail'),
    path('fees/pay/<int:fee_id>/', views.parent_pay_fee, name = 'parent_pay_fee'),

    # Admin fee URLs
    path('admin/activity-feed/', views.admin_activity_feed, name = 'admin_activity_feed'),
    path('fees/admin/', views.admin_fee_dashboard, name = 'admin_fee_dashboard'),
    path('fees/generate/', views.generate_fees, name = 'generate_fees'),
    path('fees/record-payment/<int:fee_id>/', views.record_payment, name = 'record_payment'),
    path('fees/reports/', views.fee_reports, name = 'fee_reports'),
    path('fees/waive/<int:fee_id>/', views.waive_fee, name = 'waive_fee'),

    # API endpoints
    path('api/check-fee-status/', views.check_student_fee_status, name = 'check_student_fee_status'),
    path('api/dashboard-stats/', views.dashboard_stats_api, name = 'dashboard_stats_api'),

    # Reports hub
    path('reports/', views.reports_hub, name = 'report_hub'),

    # Individual reports
    path('reports/students/', views.report_students, name = 'report_students'),
    path('reports/bus-roster/', views.report_bus_roster, name = 'report_bus_roster'),
    path('reports/parent-contacts/', views.report_parent_contacts, name = 'report_parent_contacts'),
    path('reports/performance/', views.report_performance, name = 'report_performance'),
    path('reports/audit-log/', views.report_audit_log, name = 'report_audit_log'),
]

