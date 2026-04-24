import re

def modify_index(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    mobile_css_additions = '''
    /* Fix VIEW WORK clickability and size */
    .hero-mobile-work-btn { pointer-events: auto !important; font-size: 1.1rem !important; padding: 16px 32px !important; }
    
    /* Disable click on background NEHRAWY */
    .hero-bg-text { pointer-events: none !important; }
    
    /* About and Software side-by-side */
    #about { display: grid !important; grid-template-columns: 1fr 0.8fr !important; gap: 12px !important; padding: 40px 10px !important; }
    .about-content { padding: 0 !important; border: none !important; justify-content: flex-start !important; }
    .about-skills-panel { padding: 16px !important; border: 1px solid var(--border); border-radius: 8px; gap: 12px !important; }
    .about-body { font-size: 0.65rem !important; line-height: 1.4 !important; margin-top: 12px !important; }
    .about-body p + p { margin-top: 8px !important; }
    .section-title { font-size: clamp(2rem, 8vw, 3rem) !important; margin-bottom: 8px !important; }
    .skills-label { font-size: 0.45rem !important; margin-bottom: 8px !important; }
    .skill-name { font-size: 0.6rem !important; }
    .skill-pct { font-size: 0.5rem !important; }
    .tool-chip { font-size: 0.45rem !important; padding: 2px 6px !important; }
    .about-link { margin-top: 16px !important; font-size: 0.6rem !important; }
    .about-skills-panel > div:last-child div:nth-child(2) { font-size: 0.8rem !important; }
    
    /* Bigger text above Whatsapp Me */
    .contact-title { font-size: clamp(4rem, 20vw, 8rem) !important; }
    
    /* Cancel magnetic effects */
    .btn-magnetic, .nav-links a { transform: translate(0, 0) !important; }
'''
    old_rule = '/* Disable Custom Cursor on Mobile */'
    new_rule = mobile_css_additions + '\n    ' + old_rule

    if '/* Fix VIEW WORK clickability and size */' not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def modify_work(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    mobile_css_additions = '''
      /* Bigger text above Whatsapp Me */
      .contact-title { font-size: clamp(4rem, 20vw, 8rem) !important; }
      
      /* Cancel magnetic effects */
      .btn-magnetic { transform: translate(0, 0) !important; }
'''
    old_rule = '/* Disable Custom Cursor and Video Scaling on Mobile */'
    new_rule = mobile_css_additions + '\n      ' + old_rule

    if '/* Cancel magnetic effects */' not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

modify_index('j:/Mu Website/index.html')
modify_work('j:/Mu Website/work.html')
print("Done styling mobile pt 6!")
