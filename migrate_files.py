import os
import shutil

# Move directories
os.makedirs('LibraryManagementSystem.Core/Entities', exist_ok=True)
os.makedirs('LibraryManagementSystem.Core/Enums', exist_ok=True)
os.makedirs('LibraryManagementSystem.Infrastructure/Contexts', exist_ok=True)
os.makedirs('LibraryManagementSystem.Infrastructure/Configurations', exist_ok=True)

# Copy files instead of move, to be safe.
shutil.copytree('old_backup/Models', 'LibraryManagementSystem.Core/Entities', dirs_exist_ok=True)
shutil.copytree('old_backup/Contexts', 'LibraryManagementSystem.Infrastructure/Contexts', dirs_exist_ok=True)
shutil.copytree('old_backup/Configurations', 'LibraryManagementSystem.Infrastructure/Configurations', dirs_exist_ok=True)

# Move Enums properly
if os.path.exists('LibraryManagementSystem.Core/Entities/Enums'):
    shutil.copytree('LibraryManagementSystem.Core/Entities/Enums', 'LibraryManagementSystem.Core/Enums', dirs_exist_ok=True)
    shutil.rmtree('LibraryManagementSystem.Core/Entities/Enums')

def replace_in_files(directory, old_ns, new_ns):
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.cs'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r') as f:
                    content = f.read()
                content = content.replace(f'namespace {old_ns}', f'namespace {new_ns}')
                content = content.replace('using LibraryManagementSystem.Models;', 'using LibraryManagementSystem.Core.Entities;\nusing LibraryManagementSystem.Core.Enums;')
                content = content.replace('using LibraryManagementSystem.Models.Enums;', 'using LibraryManagementSystem.Core.Enums;')
                content = content.replace('using LibraryManagementSystem.Configurations;', 'using LibraryManagementSystem.Infrastructure.Configurations;')
                with open(filepath, 'w') as f:
                    f.write(content)

replace_in_files('LibraryManagementSystem.Core/Entities', 'LibraryManagementSystem.Models', 'LibraryManagementSystem.Core.Entities')
replace_in_files('LibraryManagementSystem.Core/Enums', 'LibraryManagementSystem.Models.Enums', 'LibraryManagementSystem.Core.Enums')
replace_in_files('LibraryManagementSystem.Infrastructure/Contexts', 'LibraryManagementSystem.Contexts', 'LibraryManagementSystem.Infrastructure.Contexts')
replace_in_files('LibraryManagementSystem.Infrastructure/Configurations', 'LibraryManagementSystem.Configurations', 'LibraryManagementSystem.Infrastructure.Configurations')
