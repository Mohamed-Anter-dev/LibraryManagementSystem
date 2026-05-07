using FluentAssertions;
using LibraryManagementSystem.Core.DTOs;
using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Services.Implementations;
using Moq;
using System;
using System.Threading.Tasks;
using Xunit;

namespace LibraryManagementSystem.Tests
{
    public class LoanServiceTests
    {
        private readonly Mock<IUnitOfWork> _mockUnitOfWork;
        private readonly Mock<IGenericRepository<Book>> _mockBookRepo;
        private readonly Mock<IGenericRepository<Member>> _mockMemberRepo;
        private readonly Mock<IGenericRepository<Loan>> _mockLoanRepo;
        private readonly LoanService _loanService;

        public LoanServiceTests()
        {
            _mockUnitOfWork = new Mock<IUnitOfWork>();
            _mockBookRepo = new Mock<IGenericRepository<Book>>();
            _mockMemberRepo = new Mock<IGenericRepository<Member>>();
            _mockLoanRepo = new Mock<IGenericRepository<Loan>>();

            _mockUnitOfWork.Setup(u => u.Repository<Book>()).Returns(_mockBookRepo.Object);
            _mockUnitOfWork.Setup(u => u.Repository<Member>()).Returns(_mockMemberRepo.Object);
            _mockUnitOfWork.Setup(u => u.Repository<Loan>()).Returns(_mockLoanRepo.Object);

            _loanService = new LoanService(_mockUnitOfWork.Object);
        }

        [Fact]
        public async Task BorrowBookAsync_WhenBookUnavailable_ReturnsError()
        {
            // Arrange
            var dto = new BorrowBookDto { BookId = 1, MemberId = 1 };
            _mockBookRepo.Setup(r => r.GetByIdAsync(1)).ReturnsAsync(new Book { AvailableCopies = 0 });

            // Act
            var result = await _loanService.BorrowBookAsync(dto);

            // Assert
            result.Success.Should().BeFalse();
            result.Message.Should().Be("Book is not available.");
        }

        [Fact]
        public async Task BorrowBookAsync_WhenValid_Success()
        {
            // Arrange
            var dto = new BorrowBookDto { BookId = 1, MemberId = 1 };
            var book = new Book { AvailableCopies = 5 };
            
            _mockBookRepo.Setup(r => r.GetByIdAsync(1)).ReturnsAsync(book);
            _mockMemberRepo.Setup(r => r.GetByIdAsync(1)).ReturnsAsync(new Member { });

            // Act
            var result = await _loanService.BorrowBookAsync(dto);

            // Assert
            result.Success.Should().BeTrue();
            book.AvailableCopies.Should().Be(4); // Copies decreased
            _mockUnitOfWork.Verify(u => u.CompleteAsync(), Times.Once);
            _mockLoanRepo.Verify(r => r.AddAsync(It.Is<Loan>(l => 
                l.DueDate.Date == DateTime.Now.AddDays(14).Date && 
                l.BookId == 1 && 
                l.MemberId == 1
            )), Times.Once);
        }
    }
}
