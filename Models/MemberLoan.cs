namespace LibraryManagementSystem.Models
{
    public class MemberLoan
    {
        public DateTime DueDate { get; set; }
        public DateTime? ReturnDate { get; set; }

        #region Relationships
        public int BookId { get; set; }
        public Book Book { get; set; } = null!;
        public  int  LoanId { get; set; }
        public Loan Loan { get; set; } = null!;
        public Member Member { get; set; } = null!;
        public int MemberId { get; set; }
        #endregion
     
    }
}
