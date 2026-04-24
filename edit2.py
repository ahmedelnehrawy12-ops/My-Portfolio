import re

def modify_index(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add mobile-specific hides and adjust text sizes
    mobile_css_additions = '''
    /* Fix question marks and unnecessary elements on mobile */
    body::after { display: none !important; }
    .timecode-ui, .mist-container { display: none !important; }
    
    /* Better text sizes on mobile */
    .hero-bg-text { font-size: 25vw !important; }
    .section-title { font-size: clamp(2.5rem, 12vw, 4.5rem) !important; line-height: 0.9 !important; }
    .contact-title { font-size: clamp(3rem, 15vw, 5rem) !important; line-height: 0.9 !important; letter-spacing: 0 !important; }
    
    /* Better stats layout */
    .stats-strip { grid-template-columns: 1fr 1fr !important; gap: 0 !important; padding: 0 !important; border-bottom: none !important; }
    .stat { padding: 20px 10px !important; border-right: 1px solid var(--border) !important; border-bottom: 1px solid var(--border) !important; }
    .stat:nth-child(even) { border-right: none !important; }
    
    /* Better skills layout */
    .about-skills-panel { display: flex !important; flex-direction: column !important; gap: 24px !important; }
'''
    # Find the mobile media query and append the new rules to the end of it
    # We look for the end of the mobile media query
    # Since we added .cursor-dot earlier, let's replace that rule with the new rule + cursor rule
    old_rule = '.cursor-dot, .cursor-ring { display: none !important; }'
    new_rule = mobile_css_additions + '\n    ' + old_rule
    
    if mobile_css_additions.strip()[:10] not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def modify_work(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    mobile_css_additions = '''
      /* Fix question marks and unnecessary elements on mobile */
      body::after { display: none !important; }
      .timecode-ui, .mist-container { display: none !important; }
      
      /* Better text sizes on mobile */
      .page-title { font-size: clamp(3rem, 15vw, 5rem) !important; line-height: 0.9 !important; }
      .cta-title { font-size: clamp(2.5rem, 10vw, 4rem) !important; line-height: 0.9 !important; }
'''
    old_rule = '.cursor-dot,\n      .cursor-ring {\n        display: none !important;\n      }'
    new_rule = mobile_css_additions + '\n      ' + old_rule

    if mobile_css_additions.strip()[:10] not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

modify_index('j:/Mu Website/index.html')
modify_work('j:/Mu Website/work.html')
print("Done styling mobile!")
