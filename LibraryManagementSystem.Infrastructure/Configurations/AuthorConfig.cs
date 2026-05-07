using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Enums;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Infrastructure.Configurations
{
    public class AuthorConfig : IEntityTypeConfiguration<Author>
    {
        public void Configure(EntityTypeBuilder<Author> builder)
        {
            #region Properties
            builder.Property(X => X.FirstName)
           .HasColumnType("varchar")
           .HasMaxLength(20);

            builder.Property(X => X.LastName)
                   .HasColumnType("varchar")
                   .HasMaxLength(20); 
            #endregion
        }
    }
}
