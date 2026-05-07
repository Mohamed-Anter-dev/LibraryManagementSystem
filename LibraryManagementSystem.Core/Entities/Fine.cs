using LibraryManagementSystem.Core.Enums;
using System;

namespace LibraryManagementSystem.Core.Entities
{
    public class Fine : BaseEntity
    {
        public decimal Amount { get; set; }
        public DateTime IssuedDate { get; set; }
        public DateTime? PaidDate { get; set; }
        public FineStatus Status { get; set; }

        public int LoanId { get; set; }
        public Loan Loan { get; set; } = null!;
    }
}
