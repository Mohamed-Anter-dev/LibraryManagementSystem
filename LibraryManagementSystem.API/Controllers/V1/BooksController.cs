using Asp.Versioning;
using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Core.Wrappers;
using Microsoft.AspNetCore.Mvc;
using System.Collections.Generic;
using System.Threading.Tasks;

namespace LibraryManagementSystem.API.Controllers.V1
{
    [ApiController]
    [ApiVersion("1.0")]
    [Route("api/v{version:apiVersion}/[controller]")]
    [Produces("application/json")]
    public class BooksController : ControllerBase
    {
        private readonly ILoanService _loanService;

        public BooksController(ILoanService loanService)
        {
            _loanService = loanService;
        }

        /// <summary>Returns all books in the library with author and category info.</summary>
        [HttpGet]
        [ProducesResponseType(typeof(ApiResponse<IReadOnlyList<BookDto>>), 200)]
        public async Task<IActionResult> GetAllBooks()
        {
            var response = await _loanService.GetAllBooksAsync();
            return Ok(response);
        }
    }
}
