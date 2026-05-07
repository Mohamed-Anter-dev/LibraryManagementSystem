import os

middleware_dir = 'LibraryManagementSystem.API/Middleware'
exceptions_dir = 'LibraryManagementSystem.Core/Exceptions'
identity_dir = 'LibraryManagementSystem.Core/Identity'
controllers_dir = 'LibraryManagementSystem.API/Controllers'
dto_dir = 'LibraryManagementSystem.Core/DTOs'

os.makedirs(middleware_dir, exist_ok=True)
os.makedirs(exceptions_dir, exist_ok=True)
os.makedirs(identity_dir, exist_ok=True)

# Phase 10: Exceptions
with open(f'{exceptions_dir}/NotFoundException.cs', 'w') as f:
    f.write('''using System;

namespace LibraryManagementSystem.Core.Exceptions
{
    public class NotFoundException : Exception
    {
        public NotFoundException(string message) : base(message) { }
    }
}
''')

# Phase 10: Middleware
with open(f'{middleware_dir}/GlobalExceptionMiddleware.cs', 'w') as f:
    f.write('''using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Logging;
using System;
using System.Text.Json;
using System.Threading.Tasks;
using LibraryManagementSystem.Core.Exceptions;

namespace LibraryManagementSystem.API.Middleware
{
    public class GlobalExceptionMiddleware
    {
        private readonly RequestDelegate _next;
        private readonly ILogger<GlobalExceptionMiddleware> _logger;

        public GlobalExceptionMiddleware(RequestDelegate next, ILogger<GlobalExceptionMiddleware> logger)
        {
            _next = next;
            _logger = logger;
        }

        public async Task InvokeAsync(HttpContext context)
        {
            try
            {
                await _next(context);
            }
            catch (Exception ex)
            {
                _logger.LogError(ex, "An unhandled exception has occurred.");
                await HandleExceptionAsync(context, ex);
            }
        }

        private static Task HandleExceptionAsync(HttpContext context, Exception exception)
        {
            context.Response.ContentType = "application/json";
            
            int statusCode = StatusCodes.Status500InternalServerError;
            string title = "Internal Server Error";

            if (exception is NotFoundException)
            {
                statusCode = StatusCodes.Status404NotFound;
                title = "Resource Not Found";
            }

            context.Response.StatusCode = statusCode;

            var problemDetails = new ProblemDetails
            {
                Status = statusCode,
                Title = title,
                Detail = exception.Message
            };

            var result = JsonSerializer.Serialize(problemDetails);
            return context.Response.WriteAsync(result);
        }
    }
}
''')

# Phase 11: Identity classes
with open(f'{identity_dir}/ApplicationUser.cs', 'w') as f:
    f.write('''using Microsoft.AspNetCore.Identity;

namespace LibraryManagementSystem.Core.Identity
{
    public class ApplicationUser : IdentityUser
    {
        public string FullName { get; set; }
    }
}
''')

with open(f'{dto_dir}/AuthDto.cs', 'w') as f:
    f.write('''namespace LibraryManagementSystem.Core.DTOs
{
    public class RegisterDto
    {
        public string Email { get; set; }
        public string Password { get; set; }
        public string FullName { get; set; }
    }

    public class LoginDto
    {
        public string Email { get; set; }
        public string Password { get; set; }
    }
}
''')

# Phase 11: Auth Controller
with open(f'{controllers_dir}/AuthController.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Identity;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc;
using Microsoft.IdentityModel.Tokens;
using System;
using System.Collections.Generic;
using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Text;
using System.Threading.Tasks;

namespace LibraryManagementSystem.API.Controllers
{
    [ApiController]
    [Route("api/[controller]")]
    public class AuthController : ControllerBase
    {
        private readonly UserManager<ApplicationUser> _userManager;
        private readonly string _jwtKey = "SuperSecretKey12345678901234567890!!"; // Hardcoded for demo purposes

        public AuthController(UserManager<ApplicationUser> userManager)
        {
            _userManager = userManager;
        }

        [HttpPost("register")]
        public async Task<IActionResult> Register([FromBody] RegisterDto model)
        {
            var user = new ApplicationUser { UserName = model.Email, Email = model.Email, FullName = model.FullName };
            var result = await _userManager.CreateAsync(user, model.Password);

            if (!result.Succeeded) return BadRequest(result.Errors);
            return Ok(new { Message = "User registered successfully" });
        }

        [HttpPost("login")]
        public async Task<IActionResult> Login([FromBody] LoginDto model)
        {
            var user = await _userManager.FindByEmailAsync(model.Email);
            if (user != null && await _userManager.CheckPasswordAsync(user, model.Password))
            {
                var authClaims = new List<Claim>
                {
                    new Claim(ClaimTypes.Name, user.UserName),
                    new Claim(JwtRegisteredClaimNames.Jti, Guid.NewGuid().ToString())
                };

                var authSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(_jwtKey));

                var token = new JwtSecurityToken(
                    issuer: "LMS",
                    audience: "LMS",
                    expires: DateTime.Now.AddHours(3),
                    claims: authClaims,
                    signingCredentials: new SigningCredentials(authSigningKey, SecurityAlgorithms.HmacSha256)
                );

                return Ok(new { token = new JwtSecurityTokenHandler().WriteToken(token) });
            }
            return Unauthorized();
        }
    }
}
''')

# Update DbContext
with open('LibraryManagementSystem.Infrastructure/Contexts/LibraryDbContext.cs', 'r') as f:
    ctx = f.read()

ctx = ctx.replace('using Microsoft.EntityFrameworkCore;', 'using Microsoft.EntityFrameworkCore;\nusing Microsoft.AspNetCore.Identity.EntityFrameworkCore;\nusing LibraryManagementSystem.Core.Identity;')
ctx = ctx.replace('public class LibraryDbContext : DbContext', 'public class LibraryDbContext : IdentityDbContext<ApplicationUser>')

with open('LibraryManagementSystem.Infrastructure/Contexts/LibraryDbContext.cs', 'w') as f:
    f.write(ctx)

# Update Program.cs
with open('LibraryManagementSystem.API/Program.cs', 'r') as f:
    program_cs = f.read()

if 'using LibraryManagementSystem.API.Middleware;' not in program_cs:
    imports = '''using LibraryManagementSystem.API.Middleware;
using LibraryManagementSystem.Core.Identity;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Tokens;
using System.Text;
'''
    program_cs = imports + program_cs

    auth_config = '''
// Setup Identity
builder.Services.AddIdentity<ApplicationUser, IdentityRole>()
    .AddEntityFrameworkStores<LibraryDbContext>()
    .AddDefaultTokenProviders();

// Setup JWT
builder.Services.AddAuthentication(options =>
{
    options.DefaultAuthenticateScheme = JwtBearerDefaults.AuthenticationScheme;
    options.DefaultChallengeScheme = JwtBearerDefaults.AuthenticationScheme;
})
.AddJwtBearer(options =>
{
    options.TokenValidationParameters = new TokenValidationParameters
    {
        ValidateIssuer = true,
        ValidateAudience = true,
        ValidAudience = "LMS",
        ValidIssuer = "LMS",
        IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes("SuperSecretKey12345678901234567890!!"))
    };
});
'''
    program_cs = program_cs.replace('builder.Services.AddOpenApi();', auth_config + '\nbuilder.Services.AddOpenApi();')
    
    app_config = '''app.UseMiddleware<GlobalExceptionMiddleware>();
app.UseAuthentication();
app.UseAuthorization();
'''
    program_cs = program_cs.replace('app.UseHttpsRedirection();', app_config + '\napp.UseHttpsRedirection();')

with open('LibraryManagementSystem.API/Program.cs', 'w') as f:
    f.write(program_cs)
