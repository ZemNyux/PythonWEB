import os
import sys
from django.core.wsgi import get_wsgi_application

# The nested demo reuses the `weather` app stored in the parent folder.
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'NewApp.settings')

application = get_wsgi_application()
