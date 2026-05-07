using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Wrappers;
using System.Collections.Generic;
using System.Threading.Tasks;

namespace LibraryManagementSystem.Core.Interfaces
{
    public interface ILoanService
    {
        Task<ApiResponse<IReadOnlyList<BookDto>>> GetAllBooksAsync();
        Task<ApiResponse<int>> BorrowBookAsync(BorrowBookDto request);
        Task<ApiResponse<bool>> ReturnBookAsync(ReturnBookDto request);
    }
}
