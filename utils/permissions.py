
# Role-based permissions for the Student Management System

ROLE_PERMISSIONS = {
    "Administrator": {
        "register_student",
        "view_students",
        "search_student",
        "update_student",
        "delete_student",
        "manage_departments",
        "manage_courses",
        "manage_enrollments",
        "generate_reports",
        "manage_results",
        "manage_users"
    },

    "Staff": {
        "register_student",
        "view_students",
        "search_student",
        "update_student",
        "manage_enrollments",
        "generate_reports",
        "manage_results"
    }
}


def has_permission(user, permission):
    """Check whether an authenticated user has a permission."""

    if not isinstance(user, dict):
        return False

    role = user.get("role")

    allowed_permissions = ROLE_PERMISSIONS.get(role, set())

    return permission in allowed_permissions


def require_permission(user, permission):
    """Check permission and display a message if access is denied."""

    if has_permission(user, permission):
        return True

    print("\nAccess denied!")
    print("You do not have permission to perform this operation.")

    return False
