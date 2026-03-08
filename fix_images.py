import os

# Replace broken Unsplash IDs with Pixabay CDN URLs
# Helicopter: military helicopter in flight (Pixabay)
# Ship: cargo container ship (Pixabay)

HELICOPTER_OLD = 'https://images.unsplash.com/photo-1570710891163-6d3b5c47248b?w=600&q=80'
HELICOPTER_NEW = 'https://cdn.pixabay.com/photo/2015/09/09/21/21/helicopter-933970_1280.jpg'

SHIP_OLD = 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80'
SHIP_NEW = 'https://cdn.pixabay.com/photo/2016/11/14/04/45/ship-1822499_1280.jpg'

# Also handle w=800 variants (used in hums.html and platforms.html)
HELICOPTER_OLD_800 = 'https://images.unsplash.com/photo-1570710891163-6d3b5c47248b?w=800&q=80'
SHIP_OLD_800 = 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&q=80'
HELICOPTER_OLD_700 = 'https://images.unsplash.com/photo-1570710891163-6d3b5c47248b?w=700&q=80'
SHIP_OLD_700 = 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=700&q=80'

pages = [
    'index.html', 'hums.html', 'platforms.html', 'about.html',
    'ai-maintenance.html', 'research.html', 'resources.html', 'contact.html'
]

for p in pages:
    with open(p, 'r') as f:
        content = f.read()
    original = content
    content = content.replace(HELICOPTER_OLD, HELICOPTER_NEW)
    content = content.replace(HELICOPTER_OLD_800, HELICOPTER_NEW)
    content = content.replace(HELICOPTER_OLD_700, HELICOPTER_NEW)
    content = content.replace(SHIP_OLD, SHIP_NEW)
    content = content.replace(SHIP_OLD_800, SHIP_NEW)
    content = content.replace(SHIP_OLD_700, SHIP_NEW)
    if content != original:
        with open(p, 'w') as f:
            f.write(content)
        print('Fixed images in: ' + p)
    else:
        print('No changes: ' + p)
