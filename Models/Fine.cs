using LibraryManagementSystem.Models.Enums;

namespace LibraryManagementSystem.Models
{
    public class Fine : BaseEntity
    {
        #region Properties
        public decimal Amount { get; set; }
        public DateTime IssueDate { get; set; }
        public DateTime? PaidDate { get; set; }
        public FineStatus Status { get; set; }
        #endregion

        #region Relationships
        public int LoanId { get; set; }
        public Loan Loan { get; set; } = null!;

        #endregion
    }
}
