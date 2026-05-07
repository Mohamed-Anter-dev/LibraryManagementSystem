namespace LibraryManagementSystem.Core.DTOs
{
    public class BookDto
    {
        public int Id { get; set; }
        public string Title { get; set; }
        public decimal Price { get; set; }
        public int PublicationYear { get; set; }
        public int AvailableCopies { get; set; }
        public string AuthorName { get; set; }
        public string CategoryName { get; set; }
    }

    public class CreateBookDto
    {
        public string Title { get; set; }
        public decimal Price { get; set; }
        public int PublicationYear { get; set; }
        public int TotalCopies { get; set; }
        public int AuthorId { get; set; }
        public int CategoryId { get; set; }
    }
}
