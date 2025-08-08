param (
    [string]$RepoName = "my-repo"
)

git init
git add .
git commit -m "Initial commit"
gh repo create $RepoName --public --source=. --remote=origin --push
Write-Host "Files pushed successfully to repository: $RepoName"
