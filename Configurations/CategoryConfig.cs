using LibraryManagementSystem.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Configurations
{
    public class CategoryConfig : IEntityTypeConfiguration<Category>
    {
        public void Configure(EntityTypeBuilder<Category> builder)
        {
            #region Properties
            builder.Property(X => X.Title)
                   .HasColumnType("varchar")
                   .HasMaxLength(50);

            builder.Property(X => X.Description)
                   .HasColumnType("varchar")
                   .HasMaxLength(100);
            #endregion


        }
    }
}
