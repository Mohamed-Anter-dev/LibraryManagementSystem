using LibraryManagementSystem.Models.Enums;

namespace LibraryManagementSystem.Models
{
    public class Loan : BaseEntity
    {
        public DateTime LoanDate { get; set; }
        public LoanStatus status { get; set; }

        #region Relationships


        public Fine? Fine { get; set; }

        public ICollection<MemberLoan> LoanBooks { get; set; } = new HashSet<MemberLoan>();

        #endregion
    }
}
