import sys
import re

def process_file(filepath, is_work=False):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Fix cursor-dot
    content = content.replace('.cursor,', '.cursor-dot,')
    content = content.replace('.cursor, .cursor-ring', '.cursor-dot, .cursor-ring')
    content = content.replace('.cursor,\n      .cursor-ring', '.cursor-dot,\n      .cursor-ring')

    # 2. Nav HTML
    if '<button class="menu-btn"' not in content:
        content = content.replace('<ul class="nav-links">', '<button class="menu-btn" onclick="toggleMenu()">\n    <span></span>\n    <span></span>\n    <span></span>\n  </button>\n  <ul class="nav-links">')

    # 3. Nav CSS Main
    if '.menu-btn {' not in content:
        menu_css = '''
  .menu-btn {
    display: none;
    flex-direction: column;
    gap: 4px;
    background: none;
    border: none;
    cursor: pointer;
    z-index: 200;
  }
  .menu-btn span {
    width: 24px;
    height: 2px;
    background: var(--text);
    transition: 0.3s;
  }
'''
        content = content.replace('.nav-links a:hover { color: var(--text); }', '.nav-links a:hover { color: var(--text); }\n' + menu_css)
        content = content.replace('.nav-links a:hover,\n    .nav-links a.active {\n      color: var(--text);\n    }', '.nav-links a:hover,\n    .nav-links a.active {\n      color: var(--text);\n    }\n' + menu_css)

    # 4. Nav CSS Mobile
    if '.nav-links.active { right: 0; }' not in content:
        mobile_menu_css = '''
    .menu-btn { display: flex; }
    .nav-links { 
      position: fixed; 
      top: 0; right: -100%; 
      width: 100vw; height: 100vh; 
      background: rgba(0,0,0,0.95); 
      flex-direction: column; 
      align-items: center; 
      justify-content: center; 
      gap: 32px; 
      transition: 0.4s ease-in-out; 
      z-index: 150; 
      backdrop-filter: blur(10px);
    }
    .nav-links.active { right: 0; }
    .nav-links a { font-size: 1.5rem; letter-spacing: 0.2em; }
    .menu-btn.active span:nth-child(1) { transform: translateY(6px) rotate(45deg); }
    .menu-btn.active span:nth-child(2) { opacity: 0; }
    .menu-btn.active span:nth-child(3) { transform: translateY(-6px) rotate(-45deg); }
'''
        if not is_work:
            content = re.sub(r'\.nav-links \{ gap: 10px; font-size: 0\.6rem; \}', mobile_menu_css.strip('\n'), content)
        else:
            content = re.sub(r'\.nav-links \{\n\s*display: none;\n\s*\}', mobile_menu_css.strip('\n'), content)

    # 5. JS toggleMenu
    if 'function toggleMenu()' not in content:
        js_code = '''
  function toggleMenu() {
    document.querySelector('.nav-links').classList.toggle('active');
    document.querySelector('.menu-btn').classList.toggle('active');
  }
  document.querySelectorAll('.nav-links a').forEach(link => {
    link.addEventListener('click', () => {
      document.querySelector('.nav-links').classList.remove('active');
      document.querySelector('.menu-btn').classList.remove('active');
    });
  });
'''
        if not is_work:
            content = content.replace('const magneticBtns = document.querySelectorAll(\'.btn-magnetic\');', js_code + '\n  const magneticBtns = document.querySelectorAll(\'.btn-magnetic\');')
        else:
            content = content.replace('// Slider Controls\n    function slideGrid', js_code + '\n    // Slider Controls\n    function slideGrid')

    # 6. For work.html, wrap filter-bar
    if is_work:
        content = re.sub(r'\.filter-bar \{\n\s*padding: 20px 40px;.*?\n\s*display: flex !important;\n\s*flex-wrap: nowrap !important;\n\s*overflow-x: auto;\n\s*gap: 12px;\n\s*scrollbar-width: none;\n\s*-ms-overflow-style: none;\n\s*border-bottom: 1px solid var\(--border\);\n\s*scroll-snap-type: x mandatory;\n\s*width: 100%;\n\s*\}', 
        '.filter-bar {\n        padding: 20px;\n        display: flex !important;\n        flex-wrap: wrap !important;\n        justify-content: center;\n        gap: 8px;\n        border-bottom: 1px solid var(--border);\n        width: 100%;\n      }', content, flags=re.DOTALL)
        
        # Hide mobile arrows in work.html
        content = re.sub(r'\.filter-arrow \{\n\s*position: absolute;.*?\n\s*background: rgba\(0,0,0,0\.8\);\n\s*\}', '.filter-arrow { display: none !important; }', content, flags=re.DOTALL)
        
        # Make buttons smaller
        content = re.sub(r'\.filter-btn \{ flex-shrink: 0; white-space: nowrap; font-size: 0\.65rem; padding: 6px 16px; border: 1px solid var\(--border\); border-radius: 20px; scroll-snap-align: center; \}',
        '.filter-btn { flex-shrink: 0; white-space: nowrap; font-size: 0.65rem; padding: 6px 16px; border: 1px solid var(--border); border-radius: 20px; }', content, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

process_file('j:/Mu Website/index.html', False)
process_file('j:/Mu Website/work.html', True)
print('Done!')
