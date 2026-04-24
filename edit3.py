import re

def modify_index(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Testimonials to look like Services
    content = re.sub(
        r'\.testimonial-card \{\s*flex-shrink: 0;\s*width: 60vw;\s*padding: 16px;\s*scroll-snap-align: center;\s*opacity: 1 !important;\s*transform: none !important;\s*display: block !important;\s*\}',
        '.testimonial-card { flex-shrink: 0; width: 75vw; aspect-ratio: 1/1.2; display: flex !important; flex-direction: column; justify-content: center; padding: 24px; scroll-snap-align: center; opacity: 1 !important; transform: none !important; }',
        content
    )

    # 2. Update NEHRAWY size
    content = content.replace('.hero-bg-text { font-size: 25vw !important; }', '.hero-bg-text { font-size: 30vw !important; }')

    # 3. Update stats layout to be side by side with scrolling
    old_stats = '''    /* Better stats layout */
    .stats-strip { grid-template-columns: 1fr 1fr !important; gap: 0 !important; padding: 0 !important; border-bottom: none !important; }
    .stat { padding: 20px 10px !important; border-right: 1px solid var(--border) !important; border-bottom: 1px solid var(--border) !important; }
    .stat:nth-child(even) { border-right: none !important; }'''
    
    new_stats = '''    /* Better stats layout */
    .stats-strip { display: flex !important; gap: 12px !important; padding: 24px 20px !important; overflow-x: auto !important; scroll-snap-type: x mandatory !important; scrollbar-width: none !important; border-bottom: 1px solid var(--border) !important; }
    .stats-strip::-webkit-scrollbar { display: none; }
    .stat { flex-shrink: 0 !important; width: 45vw !important; padding: 24px 16px !important; border: 1px solid var(--border) !important; border-radius: 8px; scroll-snap-align: center !important; }'''
    
    content = content.replace(old_stats, new_stats)

    # 4. Add more section padding to avoid things melting together
    content = content.replace('section { padding: 60px 20px; }', 'section { padding: 80px 20px; }')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

modify_index('j:/Mu Website/index.html')
print("Done styling mobile pt 3!")
