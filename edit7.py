import re

def modify_index(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Inject mobile "Based In" into about-content
    based_in_html = '''    <div class="mobile-based-in desktop-only" style="margin-top: 24px;">
      <div class="skills-label" style="font-size: 0.45rem; margin-bottom: 8px;">Based In</div>
      <div style="font-family:'Bebas Neue',sans-serif; font-size:1.5rem; letter-spacing:0.05em; color:var(--text);">Egypt — Tanta</div>
      <div style="font-size:0.6rem; color:var(--muted); margin-top:4px; letter-spacing:0.1em; text-transform:uppercase;">Available for remote projects only</div>
    </div>'''
    
    if 'mobile-based-in' not in content:
        content = content.replace('      <svg width="14" height="14"', based_in_html + '\n      <svg width="14" height="14"')

    mobile_css_additions = '''
    /* Fix VIEW WORK button moving on scroll */
    .hero-mobile-work-btn {
      top: auto !important;
      bottom: 22% !important;
      transform: translateX(-50%) !important;
      padding: 18px 40px !important;
      font-size: 1.3rem !important;
    }

    /* Hide Specializations and original Based In on mobile */
    .about-skills-panel > div:nth-child(2),
    .about-skills-panel > div:nth-child(3) { display: none !important; }
    
    /* Show injected Based In */
    .mobile-based-in { display: block !important; }
    
    /* Remove arrows under work section */
    #work .slider-nav-mobile, #work .slider-arrow { display: none !important; }
    
    /* Enlarge work cards on mobile */
    .work-card { width: 92vw !important; }
'''
    old_rule = '/* Fix VIEW WORK clickability and size */'
    new_rule = mobile_css_additions + '\n    ' + old_rule

    if '/* Fix VIEW WORK button moving on scroll */' not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def modify_work(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    mobile_css_additions = '''
      /* Remove arrows under work section */
      .work-section .slider-arrow, .slider-arrow.mobile-only { display: none !important; }
      
      /* Enlarge work cards on mobile */
      .work-card { width: 92vw !important; }
'''
    old_rule = '/* Bigger text above Whatsapp Me */'
    new_rule = mobile_css_additions + '\n      ' + old_rule

    if '/* Remove arrows under work section */' not in content:
        content = content.replace(old_rule, new_rule)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

modify_index('j:/Mu Website/index.html')
modify_work('j:/Mu Website/work.html')
print("Done styling mobile pt 7!")
