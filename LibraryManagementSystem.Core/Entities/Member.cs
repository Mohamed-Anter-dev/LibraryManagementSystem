using LibraryManagementSystem.Core.Enums;

namespace LibraryManagementSystem.Core.Entities
{
    public class Member : BaseEntity
    {
        #region Properties
        public string Name { get; set; } = null!;
        public string Email { get; set; } = null!;
        public string PhoneNumber { get; set; } = null!;
        public string Address { get; set; } = null!;
        public DateTime MemberShipDate { get; set; }
        public MemberStatus status { get; set; }
        #endregion

        #region Relationships

        public ICollection<Loan> Loans { get; set; } = new HashSet<Loan>();

        #endregion
    }
}
