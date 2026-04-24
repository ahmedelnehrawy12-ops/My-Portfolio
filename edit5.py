import re

def modify_index(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add mobile-specific button to the subject reveal
    if '<a href="work.html" class="hero-mobile-work-btn">' not in content:
        content = content.replace(
            '<div class="hero-subject-reveal">\n    <a href="#about" class="hero-subject-target"></a>\n    <img src="الخلفية/no bg.png" alt="Ahmed Nehrawy" class="hero-subject">\n  </div>',
            '<div class="hero-subject-reveal">\n    <a href="#about" class="hero-subject-target"></a>\n    <img src="الخلفية/no bg.png" alt="Ahmed Nehrawy" class="hero-subject">\n    <a href="work.html" class="hero-mobile-work-btn">VIEW WORK</a>\n  </div>'
        )

    # 1. Update background hide and add mobile button CSS
    mobile_css_additions = '''    /* Hide all background effects on mobile */
    #dustCanvas { display: none !important; }
    
    /* Stats side by side without scroll */
    .stats-strip { display: grid !important; grid-template-columns: repeat(4, 1fr) !important; gap: 0 !important; padding: 12px 0 !important; overflow: hidden !important; border-bottom: 1px solid var(--border) !important; }
    .stat { flex: 1 !important; width: auto !important; padding: 4px 2px !important; border: none !important; border-right: 1px solid var(--border) !important; border-radius: 0 !important; text-align: center; }
    .stat:last-child { border-right: none !important; }
    .stat-num { font-size: 1rem !important; }
    .stat-label { font-size: 0.4rem !important; letter-spacing: 0 !important; padding-top: 4px; white-space: normal !important; line-height: 1.2; }
    
    /* Mobile Work Button on Image */
    .hero-subject-target { pointer-events: none !important; }
    .hero-mobile-work-btn {
      display: flex !important;
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      padding: 12px 24px;
      background: rgba(0,0,0,0.6);
      border: 1px solid rgba(255,255,255,0.4);
      backdrop-filter: blur(10px);
      color: #fff;
      font-size: 0.75rem;
      font-family: 'Bebas Neue', sans-serif;
      letter-spacing: 0.15em;
      text-decoration: none;
      border-radius: 50px;
      z-index: 50;
      white-space: nowrap;
    }
'''
    # We replace the previous stats block
    old_stats = '''    /* Better stats layout */
    .stats-strip { display: flex !important; gap: 12px !important; padding: 24px 20px !important; overflow-x: auto !important; scroll-snap-type: x mandatory !important; scrollbar-width: none !important; border-bottom: 1px solid var(--border) !important; }
    .stats-strip::-webkit-scrollbar { display: none; }
    .stat { flex-shrink: 0 !important; width: 45vw !important; padding: 24px 16px !important; border: 1px solid var(--border) !important; border-radius: 8px; scroll-snap-align: center !important; }'''
    
    content = content.replace(old_stats, mobile_css_additions)
    
    # Hide the button on desktop
    if '.hero-mobile-work-btn { display: none; }' not in content:
        content = content.replace('  @media (max-width: 900px) {', '  .hero-mobile-work-btn { display: none; }\n  @media (max-width: 900px) {')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def modify_work(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    mobile_css_additions = '''      /* Hide all background effects on mobile */
      #dustCanvas { display: none !important; }
'''
    if '#dustCanvas' not in content:
        content = content.replace('body::after { display: none !important; }', 'body::after { display: none !important; }\n' + mobile_css_additions)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

modify_index('j:/Mu Website/index.html')
modify_work('j:/Mu Website/work.html')
print("Done styling mobile pt 5!")
