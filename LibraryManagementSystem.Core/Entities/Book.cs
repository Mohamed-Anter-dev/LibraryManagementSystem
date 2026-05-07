namespace LibraryManagementSystem.Core.Entities
{
    public class Book : BaseEntity
    {
    #region Prorerties
 
        public string Title { get; set; } = null!;
        public decimal Price { get; set; }
        public int PublicationYear { get; set; }
        public int AvailableCopies  { get; set; }
        public int TotalCopies { get; set; }

        #endregion


        #region Relationships
        public int AuthorId { get; set; }
        public Author BookAuthor { get; set; } = null!;

        //===========Book-Category=======================
        public int CategoryId { get; set; }
        public Category BookCategory { get; set; } = null!;

        //===========Book-MemberLoans=======================

        public ICollection<Loan> Loans { get; set; } = new HashSet<Loan>();

        #endregion
    }
}
