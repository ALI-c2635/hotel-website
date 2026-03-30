import os
import glob
import re

dir_path = r"C:\Users\Iaz\Downloads\v2"

# Validation scripts to inject
validation_js = """
<script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>
<script>
document.addEventListener("DOMContentLoaded", function() {
    document.querySelectorAll("form").forEach(form => {
        form.addEventListener("submit", function(e) {
            e.preventDefault();
            
            const nameField = form.querySelector('input[type="text"], #name');
            const phoneField = form.querySelector('input[type="tel"], #phone');

            let errors = [];

            // Name validation (not numbers)
            if (nameField && nameField.value.trim() !== "") {
                const nameRegex = /^[\\s\\p{L}]+$/u;
                if (!nameRegex.test(nameField.value.trim().replace(/\\s/g, ''))) {
                    errors.push('الاسم يجب أن يحتوي على حروف فقط (لا يقبل أرقام!)');
                }
            }

            // Phone validation (numbers only)
            if (phoneField && phoneField.value.trim() !== "") {
                const phoneRegex = /^[0-9+]+$/;
                if (!phoneRegex.test(phoneField.value.trim())) {
                    errors.push('رقم الهاتف يجب أن يحتوي على أرقام فقط!');
                }
            }

            if (errors.length > 0) {
                Swal.fire({
                    title: 'خطأ في الإدخال!',
                    html: '<div style="text-align:right;">' + errors.join('<br>') + '</div>',
                    icon: 'error',
                    confirmButtonText: 'حسناً، سأقوم بالتصحيح',
                    confirmButtonColor: '#e41313'
                });
                return;
            }

            Swal.fire({
                title: 'تم بنجاح!',
                text: 'تم استلام طلبك ومراجعته، سنتواصل معك قريباً.',
                icon: 'success',
                confirmButtonText: 'حسناً، شكراً!',
                confirmButtonColor: '#28a745'
            });
            form.reset();
        });
    });
});
</script>
"""

# Files where we already have customized/premium scripts might need manual checks, 
# but for most secondary ones, we can just replace the previous injected script.

for filepath in glob.glob(os.path.join(dir_path, "*.html")):
    filename = os.path.basename(filepath)
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # If I already have a sweetalert script, let's replace it with the new validated one
    if 'Swal.fire' in content:
        # Pattern to catch the script tag and its content related to the previous injection
        pattern = r'<script src="https://cdn\.jsdelivr\.net/npm/sweetalert2@11"></script>\s*<script>.*?</script>'
        content = re.sub(pattern, validation_js, content, flags=re.DOTALL)
        
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Validated forms in {filename}")

print("Form validation update complete.")
