using Asp.Versioning;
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
