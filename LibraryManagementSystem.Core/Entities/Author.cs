namespace LibraryManagementSystem.Core.Entities
{
    public class Author : BaseEntity
    {
        #region Proprties
        public string FirstName { get; set; } = null!;
        public string LastName { get; set; } = null!;
        public DateOnly DateOfBirth { get; set; }
        #endregion

        #region Relationships

        public ICollection<Book> Books { get; set; } = new HashSet<Book>();

        #endregion
    }
}
