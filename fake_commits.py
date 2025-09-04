import os
import subprocess
from datetime import datetime, timedelta

# Folder name for your repo
REPO_PATH = "my_fake_contributions_repo"

# Create repo if not exists
if not os.path.exists(REPO_PATH):
    os.makedirs(REPO_PATH)
    subprocess.run(["git", "init"], cwd=REPO_PATH)

# Start date = 365 days ago
start_date = datetime.now() - timedelta(days=365)

for i in range(366):  # one commit for every day
    date = start_date + timedelta(days=i)
    commit_date = date.strftime("%Y-%m-%dT12:00:00")

    # Create or update a dummy file
    file_path = os.path.join(REPO_PATH, "contributions.txt")
    with open(file_path, "a") as f:
        f.write(f"Commit on {commit_date}\n")

    # Stage file
    subprocess.run(["git", "add", "contributions.txt"], cwd=REPO_PATH)

    # Commit with custom date
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = commit_date
    env["GIT_COMMITTER_DATE"] = commit_date
    subprocess.run(["git", "commit", "-m", f"Commit on {commit_date}"], cwd=REPO_PATH, env=env)

print("✅ All commits created.")
print("Next steps:")

print(f"cd {REPO_PATH}")
print("git remote add origin <YOUR_REPO_URL>")
print("git branch -M main")
print("git push origin main --force")
