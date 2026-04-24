def restore_cursor(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # If it's missing from the mobile media query, let's inject it right after /* Disable Custom Cursor on Mobile */
    if '.cursor-dot, .cursor-ring { display: none !important; }' not in content:
        content = content.replace('/* Disable Custom Cursor on Mobile */', '/* Disable Custom Cursor on Mobile */\n    .cursor-dot, .cursor-ring { display: none !important; }')
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

restore_cursor('j:/Mu Website/index.html')
restore_cursor('j:/Mu Website/work.html')
print("Restored cursor hide on mobile!")
