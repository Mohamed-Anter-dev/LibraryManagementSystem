import os

api_v1_dir = 'LibraryManagementSystem.API/Controllers/V1'
api_v2_dir = 'LibraryManagementSystem.API/Controllers/V2'
filters_dir = 'LibraryManagementSystem.API/Filters'
validators_dir = 'LibraryManagementSystem.Core/Validators'

os.makedirs(api_v1_dir, exist_ok=True)
os.makedirs(api_v2_dir, exist_ok=True)
os.makedirs(filters_dir, exist_ok=True)
os.makedirs(validators_dir, exist_ok=True)

# Phase 8: Validators
with open(f'{validators_dir}/LoanDtoValidators.cs', 'w') as f:
    f.write('''using FluentValidation;
using LibraryManagementSystem.Core.DTOs;

namespace LibraryManagementSystem.Core.Validators
{
    public class BorrowBookDtoValidator : AbstractValidator<BorrowBookDto>
    {
        public BorrowBookDtoValidator()
        {
            RuleFor(x => x.MemberId).GreaterThan(0).WithMessage("Valid Member ID is required.");
            RuleFor(x => x.BookId).GreaterThan(0).WithMessage("Valid Book ID is required.");
        }
    }

    public class ReturnBookDtoValidator : AbstractValidator<ReturnBookDto>
    {
        public ReturnBookDtoValidator()
        {
            RuleFor(x => x.LoanId).GreaterThan(0).WithMessage("Valid Loan ID is required.");
        }
    }
}
''')

# Phase 9 & 8: Filters
with open(f'{filters_dir}/ValidationFilter.cs', 'w') as f:
    f.write('''using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Filters;
using System.Linq;

namespace LibraryManagementSystem.API.Filters
{
    public class ValidationFilter : IActionFilter
    {
        public void OnActionExecuting(ActionExecutingContext context)
        {
            if (!context.ModelState.IsValid)
            {
                var errors = context.ModelState.Values
                    .SelectMany(v => v.Errors)
                    .Select(e => e.ErrorMessage)
                    .ToList();

                context.Result = new BadRequestObjectResult(new { Errors = errors });
            }
        }

        public void OnActionExecuted(ActionExecutedContext context) { }
    }
}
''')

with open(f'{filters_dir}/LoggingActionFilter.cs', 'w') as f:
    f.write('''using Microsoft.AspNetCore.Mvc.Filters;
using Microsoft.Extensions.Logging;

namespace LibraryManagementSystem.API.Filters
{
    public class LoggingActionFilter : IActionFilter
    {
        private readonly ILogger<LoggingActionFilter> _logger;

        public LoggingActionFilter(ILogger<LoggingActionFilter> logger)
        {
            _logger = logger;
        }

        public void OnActionExecuting(ActionExecutingContext context)
        {
            _logger.LogInformation($"Executing action {context.ActionDescriptor.DisplayName}");
        }

        public void OnActionExecuted(ActionExecutedContext context)
        {
            _logger.LogInformation($"Executed action {context.ActionDescriptor.DisplayName}");
        }
    }
}
''')

# Phase 6 & 7: Controllers V1
with open(f'{api_v1_dir}/LoansController.cs', 'w') as f:
    f.write('''using Asp.Versioning;
using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Core.Wrappers;
using Microsoft.AspNetCore.Mvc;
using System.Threading.Tasks;

namespace LibraryManagementSystem.API.Controllers.V1
{
    [ApiController]
    [ApiVersion("1.0")]
    [Route("api/v{version:apiVersion}/[controller]")]
    [Produces("application/json")]
    [Consumes("application/json")]
    public class LoansController : ControllerBase
    {
        private readonly ILoanService _loanService;

        public LoansController(ILoanService loanService)
        {
            _loanService = loanService;
        }

        [HttpPost("borrow")]
        [ProducesResponseType(typeof(ApiResponse<int>), 200)]
        [ProducesResponseType(400)]
        public async Task<IActionResult> BorrowBook([FromBody] BorrowBookDto request)
        {
            var response = await _loanService.BorrowBookAsync(request);
            if (!response.Success) return BadRequest(response);
            return Ok(response);
        }

        [HttpPut("return")]
        [ProducesResponseType(typeof(ApiResponse<bool>), 200)]
        [ProducesResponseType(400)]
        public async Task<IActionResult> ReturnBook([FromBody] ReturnBookDto request)
        {
            var response = await _loanService.ReturnBookAsync(request);
            if (!response.Success) return BadRequest(response);
            return Ok(response);
        }
    }
}
''')

with open(f'{api_v1_dir}/BooksController.cs', 'w') as f:
    f.write('''using Asp.Versioning;
using Microsoft.AspNetCore.Mvc;

namespace LibraryManagementSystem.API.Controllers.V1
{
    [ApiController]
    [ApiVersion("1.0")]
    [Route("api/v{version:apiVersion}/[controller]")]
    [Produces("application/json")]
    public class BooksController : ControllerBase
    {
        [HttpGet]
        public IActionResult GetBooks()
        {
            return Ok(new[] { new { Id = 1, Title = "V1 Book" } });
        }
    }
}
''')

# Phase 7: Controllers V2
with open(f'{api_v2_dir}/BooksController.cs', 'w') as f:
    f.write('''using Asp.Versioning;
using Microsoft.AspNetCore.Mvc;

namespace LibraryManagementSystem.API.Controllers.V2
{
    [ApiController]
    [ApiVersion("2.0")]
    [Route("api/v{version:apiVersion}/[controller]")]
    [Produces("application/json")]
    public class BooksController : ControllerBase
    {
        [HttpGet]
        public IActionResult GetBooks()
        {
            return Ok(new[] { new { Id = 1, Title = "V2 Book - Enriched with Author Name", AuthorName = "Jane Doe" } });
        }
    }
}
''')

# Update Program.cs
with open('LibraryManagementSystem.API/Program.cs', 'r') as f:
    program_cs = f.read()

if 'using Asp.Versioning;' not in program_cs:
    program_cs = 'using Asp.Versioning;\nusing LibraryManagementSystem.API.Filters;\nusing FluentValidation;\nusing FluentValidation.AspNetCore;\nusing LibraryManagementSystem.Core.Validators;\n' + program_cs

    api_config = '''
// Add API Versioning
builder.Services.AddApiVersioning(options =>
{
    options.DefaultApiVersion = new ApiVersion(1, 0);
    options.AssumeDefaultVersionWhenUnspecified = true;
    options.ReportApiVersions = true;
}).AddMvc().AddApiExplorer(options =>
{
    options.GroupNameFormat = "'v'VVV";
    options.SubstituteApiVersionInUrl = true;
});

// Add Controllers with Filters
builder.Services.AddControllers(options =>
{
    options.Filters.Add<ValidationFilter>();
    options.Filters.Add<LoggingActionFilter>();
});

// Add FluentValidation
builder.Services.AddFluentValidationAutoValidation();
builder.Services.AddValidatorsFromAssemblyContaining<BorrowBookDtoValidator>();
'''
    program_cs = program_cs.replace('builder.Services.AddOpenApi();', api_config + '\nbuilder.Services.AddOpenApi();')
    program_cs = program_cs.replace('app.UseHttpsRedirection();', 'app.UseHttpsRedirection();\napp.MapControllers();')

with open('LibraryManagementSystem.API/Program.cs', 'w') as f:
    f.write(program_cs)

