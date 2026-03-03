# Update WordPress page 2032 via XML-RPC
# XML-RPC handles Japanese text well with proper encoding

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$xmlRpcUrl = "https://infinityai.mistystark.com/xmlrpc.php"

# Read the HTML content from the file
$contentFile = "D:\100_MyFolderD\000_TeamMisty\Infinityai\html\full_page_content.html"
$htmlContent = Get-Content -Path $contentFile -Raw -Encoding UTF8

# XML-RPC method: wp.editPost
# Parameters: blog_id (0), username, password, post_id, content struct
# Since we don't have the password, let's try the REST API approach with a fresh login session

# Alternative: Use WordPress admin session to get fresh nonce and update

# Let's get the admin page first to extract fresh nonce
$session = New-Object Microsoft.PowerShell.Commands.WebRequestSession

# First, visit the login page
Write-Host "Step 1: Visiting login page..."
$loginPage = Invoke-WebRequest -Uri "https://infinityai.mistystark.com/wp-login.php" -SessionVariable session -UseBasicParsing
Write-Host "Login page status: $($loginPage.StatusCode)"

# Check if we need to handle SiteGuard redirect
$currentUrl = $loginPage.BaseResponse.ResponseUri
if ($currentUrl) {
    Write-Host "Redirected to: $currentUrl"
}

# Check for cookies
Write-Host "Cookies in session: $($session.Cookies.Count)"
foreach ($cookie in $session.Cookies.GetCookies("https://infinityai.mistystark.com")) {
    Write-Host " - $($cookie.Name) = $($cookie.Value.Substring(0, [Math]::Min(20, $cookie.Value.Length)))..."
}

Write-Host "`nNote: Cannot proceed with login - SiteGuard CAPTCHA protection is active."
Write-Host "Recommendation: Use browser-based approach instead."
