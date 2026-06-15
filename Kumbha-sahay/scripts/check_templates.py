import os, hashlib
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','kumbha.settings')
django.setup()
from django.template.loader import get_template
from django.conf import settings

def print_template_info(name):
    try:
        t = get_template(name)
        origin = getattr(t, 'origin', None)
        print(f"TEMPLATE: {name}")
        if origin:
            print(' origin name:', getattr(origin, 'name', None))
            print(' origin template_name:', getattr(origin, 'template_name', None))
            print(' origin loader:', getattr(origin, 'loader', None))
            path = getattr(origin, 'name', None)
            if path and os.path.exists(path):
                print(' file exists at:', path)
                with open(path, 'r', encoding='utf-8') as f:
                    print('--- start of file preview ---')
                    for i,line in enumerate(f.readlines()[:20]):
                        print(line.rstrip())
                    print('--- end preview ---')
        else:
            print(' No origin attribute on template (may be cached or from app package)')
    except Exception as e:
        print('Error loading template', name, e)

print('STATIC_ROOT =', settings.STATIC_ROOT)
print('STATICFILES_DIRS =', settings.STATICFILES_DIRS)
print('DEBUG =', settings.DEBUG)
print('\nChecking templates...')
print_template_info('accommodation/booking.html')
print_template_info('accommodation/list.html')

# checksum of deployed static file
static_path = os.path.join(settings.STATIC_ROOT or '', 'css', 'style.css')
print('\nDeployed static file path (static_root/css/style.css):', static_path)
if os.path.exists(static_path):
    h = hashlib.md5()
    with open(static_path,'rb') as f:
        h.update(f.read())
    print(' deployed style.css md5:', h.hexdigest())
else:
    print(' deployed style.css not found at STATIC_ROOT')

# checksum of workspace static file
workspace_static = os.path.join(settings.BASE_DIR, 'static', 'css', 'style.css')
print(' workspace static file path:', workspace_static)
if os.path.exists(workspace_static):
    h2 = hashlib.md5()
    with open(workspace_static,'rb') as f:
        h2.update(f.read())
    print(' workspace style.css md5:', h2.hexdigest())
else:
    print(' workspace style.css not found')

print('\nProject BASE_DIR:', settings.BASE_DIR)
