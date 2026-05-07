using LibraryManagementSystem.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Configurations
{
    public class FineConfig : IEntityTypeConfiguration<Fine>
    {
        public void Configure(EntityTypeBuilder<Fine> builder)
        {
            #region Properties
            builder.Property(X => X.Amount)
                   .HasPrecision(6, 2);

            builder.Property(X => X.Status)
                      .HasMaxLength(7)
                      .HasColumnType("varchar")
                      .HasConversion<string>();

            builder.Property(X => X.IssueDate)
                   .HasDefaultValueSql("GETDATE()");
            #endregion

            #region Relationships

            builder.HasOne(X => X.Loan)
                   .WithOne(L => L.Fine)
                   .HasForeignKey<Fine>(F => F.LoanId);
                   

            #endregion
        }
    }
}
