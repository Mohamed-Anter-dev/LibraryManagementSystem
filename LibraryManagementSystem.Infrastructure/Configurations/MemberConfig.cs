using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Enums;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Infrastructure.Configurations
{
    public class MemberConfig : IEntityTypeConfiguration<Member>
    {
        public void Configure(EntityTypeBuilder<Member> builder)
        {
            #region Properties
            builder.Property(X => X.Name)
           .HasColumnType("varchar")
           .HasMaxLength(50);

            builder.Property(X => X.Email)
                   .HasColumnType("varchar")
                   .HasMaxLength(100);

            builder.Property(X => X.PhoneNumber)
                   .HasColumnType("varchar")
                   .HasMaxLength(11);

            builder.Property(X => X.Address)
                   .HasColumnType("varchar")
                   .HasMaxLength(100);

            builder.Property(X => X.MemberShipDate)
                   .HasDefaultValueSql("CURRENT_TIMESTAMP");

            builder.Property(X => X.status)
                   .HasMaxLength(9)
                   .HasColumnType("varchar")
                   .HasConversion<string>();

            builder.ToTable(Tb =>
            {
                Tb.HasCheckConstraint(name: "ValidEmailCheck", sql: "Email Like '_%@_%._%'");
                Tb.HasCheckConstraint("ValidNumberCheck", "PhoneNumber LIKE '01%' AND PhoneNumber NOT LIKE '%[^0-9]%'");
            }); 
            #endregion

        }
    }
}
