using Asp.Versioning;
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
