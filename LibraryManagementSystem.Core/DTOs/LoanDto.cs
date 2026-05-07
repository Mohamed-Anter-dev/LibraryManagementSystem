using System;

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
