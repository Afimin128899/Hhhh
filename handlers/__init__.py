from .start import router as start_router
from .menu import router as menu_router
from .tasks import router as tasks_router
from .profile import router as profile_router
from .referrals import router as referrals_router
from .top import router as top_router
from .withdraw import router as withdraw_router
from .admin import router as admin_router

routers = [
    start_router,
    menu_router,
    tasks_router,
    profile_router,
    referrals_router,
    top_router,
    withdraw_router,
    admin_router,
]
