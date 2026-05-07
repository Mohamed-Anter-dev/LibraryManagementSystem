using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Enums;
using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Core.Wrappers;
using Microsoft.EntityFrameworkCore;
using LibraryManagementSystem.Infrastructure.Contexts;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;

namespace LibraryManagementSystem.Services.Implementations
{
    public class LoanService : ILoanService
    {
        private readonly IUnitOfWork _unitOfWork;
        private readonly LibraryDbContext _context;

        public LoanService(IUnitOfWork unitOfWork, LibraryDbContext context)
        {
            _unitOfWork = unitOfWork;
            _context = context;
        }

        public async Task<ApiResponse<IReadOnlyList<BookDto>>> GetAllBooksAsync()
        {
            var books = await _context.Books
                .Include(b => b.BookAuthor)
                .Include(b => b.BookCategory)
                .Select(b => new BookDto
                {
                    Id = b.Id,
                    Title = b.Title,
                    Price = b.Price,
                    PublicationYear = b.PublicationYear,
                    AvailableCopies = b.AvailableCopies,
                    AuthorName = b.BookAuthor.FirstName + " " + b.BookAuthor.LastName,
                    CategoryName = b.BookCategory.Title
                })
                .ToListAsync();

            return new ApiResponse<IReadOnlyList<BookDto>>(books, $"{books.Count} book(s) found.");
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
                Status = LoanStatus.Borrowed, 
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

            if (loan == null || loan.Status == LoanStatus.Returned)
                return new ApiResponse<bool>("Invalid or already returned loan.");

            loan.ReturnDate = DateTime.Now;
            loan.Status = LoanStatus.Returned;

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
                    Status = FineStatus.Pending,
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
