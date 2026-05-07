using FluentValidation;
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
