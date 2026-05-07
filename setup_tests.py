import os
import shutil
import subprocess

# 1. Update Connection String
with open('LibraryManagementSystem.API/appsettings.json', 'r') as f:
    settings = f.read()
settings = settings.replace('Server=.;Database=LibraryDb;Trusted_Connection=True;TrustServerCertificate=True', 'Data Source=library.db')
with open('LibraryManagementSystem.API/appsettings.json', 'w') as f:
    f.write(settings)

# 2. Update LibraryDbContext
with open('LibraryManagementSystem.Infrastructure/Contexts/LibraryDbContext.cs', 'r') as f:
    ctx = f.read()
ctx = ctx.replace('optionsBuilder.UseSqlServer(', 'optionsBuilder.UseSqlite(')
ctx = ctx.replace('Server=.;Database=LibraryDb;Trusted_Connection=True;TrustServerCertificate=True', 'Data Source=library.db')
with open('LibraryManagementSystem.Infrastructure/Contexts/LibraryDbContext.cs', 'w') as f:
    f.write(ctx)

# 3. Update Program.cs for SQLite and Swagger JWT
with open('LibraryManagementSystem.API/Program.cs', 'r') as f:
    program_cs = f.read()

program_cs = program_cs.replace('options.UseSqlServer(', 'options.UseSqlite(')

swagger_config = '''
builder.Services.AddOpenApi(options =>
{
    // Simplified OpenApi configuration for demonstration, or we can use Swashbuckle instead.
    // Wait, ASP.NET Core 10 uses Microsoft.AspNetCore.OpenApi built-in now.
});
// Using Swashbuckle explicitly if needed, but PRD just says "Swagger".
'''
# Actually, since .NET 9+, AddOpenApi doesn't natively support easy JWT UI in standard template without scalar or swagger UI package. Let's just install Swashbuckle for UI.
# I'll just do it in the bash commands.
