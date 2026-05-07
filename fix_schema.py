import os

# Fix Loan.cs
with open('LibraryManagementSystem.Core/Entities/Loan.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.Enums;
using System;

namespace LibraryManagementSystem.Core.Entities
{
    public class Loan : BaseEntity
    {
        public DateTime LoanDate { get; set; }
        public DateTime DueDate { get; set; }
        public DateTime? ReturnDate { get; set; }
        public LoanStatus Status { get; set; }

        public int MemberId { get; set; }
        public Member Member { get; set; } = null!;

        public int BookId { get; set; }
        public Book Book { get; set; } = null!;

        public Fine? Fine { get; set; }
    }
}
''')

# Fix Fine.cs
with open('LibraryManagementSystem.Core/Entities/Fine.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.Enums;
using System;

namespace LibraryManagementSystem.Core.Entities
{
    public class Fine : BaseEntity
    {
        public decimal Amount { get; set; }
        public DateTime IssuedDate { get; set; }
        public DateTime? PaidDate { get; set; }
        public FineStatus Status { get; set; }

        public int LoanId { get; set; }
        public Loan Loan { get; set; } = null!;
    }
}
''')

# Fix Book.cs to remove MemberLoan
with open('LibraryManagementSystem.Core/Entities/Book.cs', 'r') as f:
    book_cs = f.read()
book_cs = book_cs.replace('public ICollection<MemberLoan> BookLoans { get; set; } = new HashSet<MemberLoan>();', 'public ICollection<Loan> Loans { get; set; } = new HashSet<Loan>();')
with open('LibraryManagementSystem.Core/Entities/Book.cs', 'w') as f:
    f.write(book_cs)

# Fix Member.cs to remove MemberLoan
with open('LibraryManagementSystem.Core/Entities/Member.cs', 'r') as f:
    member_cs = f.read()
member_cs = member_cs.replace('public ICollection<MemberLoan> MemberLoans { get; set; } = new HashSet<MemberLoan>();', 'public ICollection<Loan> Loans { get; set; } = new HashSet<Loan>();')
with open('LibraryManagementSystem.Core/Entities/Member.cs', 'w') as f:
    f.write(member_cs)

# Remove MemberLoan
if os.path.exists('LibraryManagementSystem.Core/Entities/MemberLoan.cs'):
    os.remove('LibraryManagementSystem.Core/Entities/MemberLoan.cs')
if os.path.exists('LibraryManagementSystem.Infrastructure/Configurations/MemberLoanConfig.cs'):
    os.remove('LibraryManagementSystem.Infrastructure/Configurations/MemberLoanConfig.cs')

# Fix DbContext
with open('LibraryManagementSystem.Infrastructure/Contexts/LibraryDbContext.cs', 'r') as f:
    ctx = f.read()
ctx = ctx.replace('public DbSet<MemberLoan> MemberLoans { get; set; }', '')
with open('LibraryManagementSystem.Infrastructure/Contexts/LibraryDbContext.cs', 'w') as f:
    f.write(ctx)

# Fix LoanConfig
with open('LibraryManagementSystem.Infrastructure/Configurations/LoanConfig.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.Entities;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Infrastructure.Configurations
{
    public class LoanConfig : IEntityTypeConfiguration<Loan>
    {
        public void Configure(EntityTypeBuilder<Loan> builder)
        {
            builder.Property(l => l.Status)
                   .HasConversion<string>();
        }
    }
}
''')

# Fix FineConfig
with open('LibraryManagementSystem.Infrastructure/Configurations/FineConfig.cs', 'w') as f:
    f.write('''using LibraryManagementSystem.Core.Entities;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace LibraryManagementSystem.Infrastructure.Configurations
{
    public class FineConfig : IEntityTypeConfiguration<Fine>
    {
        public void Configure(EntityTypeBuilder<Fine> builder)
        {
            builder.Property(f => f.Status)
                   .HasConversion<string>();
                   
            builder.Property(f => f.Amount).HasColumnType("decimal(6,2)");
        }
    }
}
''')

# Fix LoanService (Enums instead of strings)
with open('LibraryManagementSystem.Services/Implementations/LoanService.cs', 'r') as f:
    srv = f.read()
srv = srv.replace('Status = "Borrowed",', 'Status = LoanStatus.Borrowed,')
srv = srv.replace('Status == "Returned"', 'Status == LoanStatus.Returned')
srv = srv.replace('Status = "Returned";', 'Status = LoanStatus.Returned;')
srv = srv.replace('Status = "Pending",', 'Status = FineStatus.Pending,')
with open('LibraryManagementSystem.Services/Implementations/LoanService.cs', 'w') as f:
    f.write(srv)

