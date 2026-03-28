using LibraryManagementSystem.Models.Enums;

namespace LibraryManagementSystem.Models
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

        public ICollection<MemberLoan> MemberLoans { get; set; } = new HashSet<MemberLoan>();

        #endregion
    }
}
