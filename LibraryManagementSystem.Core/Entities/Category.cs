namespace LibraryManagementSystem.Core.Entities
{
    public class Category : BaseEntity
    {
        #region Properties
        public string Title { get; set; } = null!;
        public string Description { get; set; } = null!;
        #endregion

        #region Relationships

        public ICollection<Book> CategoryBooks { get; set; } = new HashSet<Book>();

        #endregion
    }
}
