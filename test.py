# # Start from main
# git switch main
# git pull

# # Create a branch for a new feature
# git switch -c feature/<descriptive-name>

# # Work, then commit
# git add .
# git commit -m "Describe the change"

# # Publish the branch
# git push -u origin feature/<descriptive-name>

# # Open a Pull Request on GitHub and merge it

# # Sync your local main
# git switch main
# git pull

# # Optionally clean up the merged branch
# git branch -d feature/<descriptive-name>