import os
import glob
import re

dir_path = r"C:\Users\Iaz\Downloads\v2"

# Files we already fully redesigned
skip_files = ['booking.html', 'contact.html', 'offers.html']

global_script = """
<script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>
<script>
document.addEventListener("DOMContentLoaded", function() {
    document.querySelectorAll("form").forEach(form => {
        form.addEventListener("submit", function(e) {
            e.preventDefault();
            Swal.fire({
                title: 'تم بنجاح!',
                text: 'تم استلام طلبك وسنتواصل معك.',
                icon: 'success',
                confirmButtonText: 'حسناً',
                confirmButtonColor: '#e41313'
            });
            form.reset();
        });
    });
});
</script>
"""

back_button_html = """
<a href="javascript:history.back()" style="position: fixed; top: 20px; left: 20px; background-color: rgba(255,255,255,0.9); color: #333; padding: 10px 20px; border-radius: 30px; text-decoration: none; z-index: 9999; font-family: Tajawal, Arial, sans-serif; font-weight:bold; box-shadow: 0 4px 10px rgba(0,0,0,0.2); transition: all 0.3s ease; border: 1px solid #ccc; font-size: 16px;" onmouseover="this.style.backgroundColor='#e41313'; this.style.color='white'; this.style.transform='scale(1.05)';" onmouseout="this.style.backgroundColor='rgba(255,255,255,0.9)'; this.style.color='#333'; this.style.transform='scale(1)';">
    &larr; رجوع
</a>
"""

for filepath in glob.glob(os.path.join(dir_path, "*.html")):
    filename = os.path.basename(filepath)
    if filename in skip_files:
        continue
        
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        with open(filepath, 'r', encoding='windows-1256') as f:
            content = f.read()

    modified = False

    # Add global script if missing
    if "sweetalert2" not in content and '</body>' in content:
        content = content.replace('</body>', global_script + '\n</body>')
        modified = True

    # Add back button if missing
    if "history.back()" not in content and '<body' in content:
        content = re.sub(r'(<body[^>]*>)', r'\1\n' + back_button_html, content, count=1, flags=re.IGNORECASE)
        modified = True

    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filename}")

print("Batch HTML processing complete.")
