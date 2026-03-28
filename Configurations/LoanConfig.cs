using LibraryManagementSystem.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Configurations
{
    public class LoanConfig : IEntityTypeConfiguration<Loan>
    {
        public void Configure(EntityTypeBuilder<Loan> builder)
        {
            #region Properties
            builder.Property(X => X.status)
                      .HasMaxLength(8)
                      .HasColumnType("varchar")
                      .HasConversion<string>();

            builder.Property(X => X.LoanDate)
                   .HasDefaultValueSql("GETDATE()"); 
            #endregion
        }
    }
}
