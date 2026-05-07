using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Enums;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Infrastructure.Configurations
{
    public class BookConfig : IEntityTypeConfiguration<Book>
    {
        #region Props
        public void Configure(EntityTypeBuilder<Book> builder)
        {
            builder.Property(X => X.Title)
                   .HasColumnType("varchar")
                   .HasMaxLength(50);

            builder.Property(X => X.Price)
                   .HasPrecision(6, 2);

            builder.ToTable(Tb =>
            {
                Tb.HasCheckConstraint(name: "PublicationYear", sql: "PublicationYear > 0");
                Tb.HasCheckConstraint(name: "AvailableCopies", sql: "AvailableCopies <= TotalCopies");
            });
#endregion
            #region Relationships
            builder.HasOne(X => X.BookAuthor)
                   .WithMany(x => x.Books)
                   .HasForeignKey(x => x.AuthorId)
                   .OnDelete(DeleteBehavior.Restrict);// no action

            builder.HasOne(X => X.BookCategory)
                     .WithMany(x => x.CategoryBooks)
                     .HasForeignKey(x => x.CategoryId);
                     





            #endregion








        }
    }
}
