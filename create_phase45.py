import os

core_wrappers_dir = 'LibraryManagementSystem.Core/Wrappers'
os.makedirs(core_wrappers_dir, exist_ok=True)

with open(f'{core_wrappers_dir}/ApiResponse.cs', 'w') as f:
    f.write('''namespace LibraryManagementSystem.Core.Wrappers
{
    public class ApiResponse<T>
    {
        public bool Success { get; set; }
        public string Message { get; set; }
        public T Data { get; set; }

        public ApiResponse(T data, string message = null)
        {
            Success = true;
            Message = message;
            Data = data;
        }

        public ApiResponse(string message)
        {
            Success = false;
            Message = message;
        }
    }
}
''')

with open(f'{core_wrappers_dir}/PagedResult.cs', 'w') as f:
    f.write('''using System.Collections.Generic;

namespace LibraryManagementSystem.Core.Wrappers
{
    public class PagedResult<T>
    {
        public int TotalCount { get; set; }
        public int PageNumber { get; set; }
        public int PageSize { get; set; }
        public IReadOnlyList<T> Data { get; set; }
    }
}
''')

core_dtos_dir = 'LibraryManagementSystem.Core/DTOs'
os.makedirs(core_dtos_dir, exist_ok=True)

with open(f'{core_dtos_dir}/BookDto.cs', 'w') as f:
    f.write('''namespace LibraryManagementSystem.Core.DTOs
{
    public class BookDto
    {
        public int Id { get; set; }
        public string Title { get; set; }
        public decimal Price { get; set; }
        public int PublicationYear { get; set; }
        public int AvailableCopies { get; set; }
        public string AuthorName { get; set; }
        public string CategoryName { get; set; }
    }

    public class CreateBookDto
    {
        public string Title { get; set; }
        public decimal Price { get; set; }
        public int PublicationYear { get; set; }
        public int TotalCopies { get; set; }
        public int AuthorId { get; set; }
        public int CategoryId { get; set; }
    }
}
''')

with open(f'{core_dtos_dir}/LoanDto.cs', 'w') as f:
    f.write('''using System;

namespace LibraryManagementSystem.Core.DTOs
{
    public class BorrowBookDto
    {
        public int MemberId { get; set; }
        public int BookId { get; set; }
    }

    public class ReturnBookDto
    {
        public int LoanId { get; set; }
    }
}
''')

core_interfaces_dir = 'LibraryManagementSystem.Core/Interfaces'

with open(f'{core_interfaces_dir}/ILoanService.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Wrappers;
using System.Threading.Tasks;

namespace LibraryManagementSystem.Core.Interfaces
{
    public interface ILoanService
    {
        Task<ApiResponse<int>> BorrowBookAsync(BorrowBookDto request);
        Task<ApiResponse<bool>> ReturnBookAsync(ReturnBookDto request);
    }
}
''')

services_dir = 'LibraryManagementSystem.Services/Implementations'
os.makedirs(services_dir, exist_ok=True)

with open(f'{services_dir}/LoanService.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Enums;
using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Core.Wrappers;
using System;
using System.Threading.Tasks;

namespace LibraryManagementSystem.Services.Implementations
{
    public class LoanService : ILoanService
    {
        private readonly IUnitOfWork _unitOfWork;

        public LoanService(IUnitOfWork unitOfWork)
        {
            _unitOfWork = unitOfWork;
        }

        public async Task<ApiResponse<int>> BorrowBookAsync(BorrowBookDto request)
        {
            var bookRepo = _unitOfWork.Repository<Book>();
            var book = await bookRepo.GetByIdAsync(request.BookId);
            
            if (book == null || book.AvailableCopies <= 0)
                return new ApiResponse<int>("Book is not available.");

            var memberRepo = _unitOfWork.Repository<Member>();
            var member = await memberRepo.GetByIdAsync(request.MemberId);

            if (member == null)
                return new ApiResponse<int>("Member not found.");

            // Business logic: DueDate = LoanDate + 14 days
            var loan = new Loan
            {
                LoanDate = DateTime.Now,
                DueDate = DateTime.Now.AddDays(14),
                // Assuming string status for now based on PRD, but it could be Enum
                Status = "Borrowed", 
                MemberId = request.MemberId,
                BookId = request.BookId
            };

            book.AvailableCopies -= 1;
            bookRepo.Update(book);

            await _unitOfWork.Repository<Loan>().AddAsync(loan);
            await _unitOfWork.CompleteAsync();

            return new ApiResponse<int>(loan.Id, "Book borrowed successfully.");
        }

        public async Task<ApiResponse<bool>> ReturnBookAsync(ReturnBookDto request)
        {
            var loanRepo = _unitOfWork.Repository<Loan>();
            var loan = await loanRepo.GetByIdAsync(request.LoanId);

            if (loan == null || loan.Status == "Returned")
                return new ApiResponse<bool>("Invalid or already returned loan.");

            loan.ReturnDate = DateTime.Now;
            loan.Status = "Returned";

            var bookRepo = _unitOfWork.Repository<Book>();
            var book = await bookRepo.GetByIdAsync(loan.BookId);
            if (book != null)
            {
                book.AvailableCopies += 1;
                bookRepo.Update(book);
            }

            // Fine calculation
            if (loan.ReturnDate > loan.DueDate)
            {
                int overdueDays = (loan.ReturnDate.Value - loan.DueDate).Days;
                decimal dailyRate = 2.0m; // Arbitrary rate
                var fine = new Fine
                {
                    Amount = overdueDays * dailyRate,
                    IssuedDate = DateTime.Now,
                    Status = "Pending",
                    LoanId = loan.Id
                };
                await _unitOfWork.Repository<Fine>().AddAsync(fine);
            }

            loanRepo.Update(loan);
            await _unitOfWork.CompleteAsync();

            return new ApiResponse<bool>(true, "Book returned successfully.");
        }
    }
}
''')

api_ext_dir = 'LibraryManagementSystem.API/Extensions'
os.makedirs(api_ext_dir, exist_ok=True)

with open(f'{api_ext_dir}/ServiceExtensions.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Infrastructure.Repositories;
using LibraryManagementSystem.Services.Implementations;
using Microsoft.Extensions.DependencyInjection;

namespace LibraryManagementSystem.API.Extensions
{
    public static class ServiceExtensions
    {
        public static void AddApplicationServices(this IServiceCollection services)
        {
            services.AddScoped(typeof(IGenericRepository<>), typeof(GenericRepository<>));
            services.AddScoped<IUnitOfWork, UnitOfWork>();
            services.AddScoped<ILoanService, LoanService>();
        }
    }
}
''')

# Register in Program.cs
with open('LibraryManagementSystem.API/Program.cs', 'r') as f:
    program_cs = f.read()

program_cs = program_cs.replace('using LibraryManagementSystem.Infrastructure.Contexts;', 'using LibraryManagementSystem.Infrastructure.Contexts;\nusing LibraryManagementSystem.API.Extensions;')
program_cs = program_cs.replace('builder.Services.AddOpenApi();', 'builder.Services.AddOpenApi();\nbuilder.Services.AddApplicationServices();')

with open('LibraryManagementSystem.API/Program.cs', 'w') as f:
    f.write(program_cs)
