import re

def modify_index(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Smaller Software section on mobile
    mobile_css_additions = '''    /* Smaller Software section on mobile */
    .skills-label { font-size: 0.55rem !important; margin-bottom: 16px !important; }
    .skill-item { margin-top: 12px !important; }
    .skill-name { font-size: 0.85rem !important; }
    .skill-pct { font-size: 0.6rem !important; }
    .tool-chip { font-size: 0.55rem !important; padding: 4px 10px !important; }
    .about-skills-panel > div:last-child div:nth-child(2) { font-size: 1.5rem !important; } /* Based in text */
'''
    old_rule = '/* Better skills layout */'
    new_rule = mobile_css_additions + '\n    ' + old_rule

    if mobile_css_additions.strip()[:10] not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

modify_index('j:/Mu Website/index.html')
print("Done styling mobile pt 4!")
