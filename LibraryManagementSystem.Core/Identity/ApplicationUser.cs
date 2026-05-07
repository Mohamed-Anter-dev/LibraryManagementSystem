using Microsoft.AspNetCore.Identity;

namespace LibraryManagementSystem.Core.Identity
{
    public class ApplicationUser : IdentityUser
    {
        public string FullName { get; set; }
    }
}
