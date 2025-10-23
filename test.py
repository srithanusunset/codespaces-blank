from github_models import GitHubModel

model = GitHubModel("gpt-4o-mini")  # Example model
response = model.complete("Write a haiku about Codespaces at night")
print(response)