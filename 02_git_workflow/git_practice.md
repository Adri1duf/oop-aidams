# Git mini exercise - commands and answers

Final repo of the exercise (Part 11): https://github.com/Adri1duf/bash-installer

## Part 1 - Setup and config

```bash
git --version
git config --global user.name "Adri1duf"
git config --global user.email "Adri1duf@users.noreply.github.com"
```

## Part 2 - First repository

```bash
mkdir my-first-repo
cd my-first-repo
git init
touch readme.txt
```

## Part 3 - First commit

```bash
git status
git add readme.txt
git commit -m "Add readme file"
git log
```

## Part 4 - Make changes

```bash
echo "This is my first Git repo." >> readme.txt
git status
git add readme.txt
git commit -m "Add project description to readme"
git log --oneline
```

`git status` shows that `readme.txt` is **modified but not staged**: Git knows the file changed since the last commit, but the change is not in the next commit yet.

Number of commits: **2**.

## Part 5 - Exploration

- `git diff` shows the line-by-line differences between the working files and the last staged/committed version (what I changed and haven't staged yet).
- `git log --oneline` shows the commit history, one line per commit: short hash + message.

## Part 6 - Branches

```bash
git branch                    # list branches
git branch feature-script     # create
git switch feature-script     # switch (or git checkout feature-script)
git switch -c dev             # create + switch in one command (or git checkout -b dev)
git switch feature-script
git branch                    # the current branch has a *
```

## Part 7 - Bash script on a branch

```bash
git branch                    # check we are on feature-script
touch install.sh
```

`install.sh`:

```bash
#!/bin/bash
echo "Starting installation..."
sudo apt update
sudo apt install -y htop
echo "Installation complete!"
```

```bash
chmod +x install.sh
git add install.sh
git commit -m "Add install script"
git log --oneline
```

## Part 8 - Merge

```bash
git switch main
ls
```

`install.sh` is **not** there: it was committed on `feature-script`, and `main` doesn't have that commit yet.

```bash
git merge feature-script
ls                            # install.sh is now there
git log --oneline             # the "Add install script" commit is now in main's history
git branch -d feature-script
```

## Part 9 - Push to GitHub

```bash
git remote add origin https://github.com/Adri1duf/my-first-repo.git
git push -u origin main
```

After refreshing, GitHub shows the files (`readme.txt`, `install.sh`) and the commit history.

## Part 10 - Delete and clone

```bash
cd ..
rm -rf my-first-repo
git clone https://github.com/Adri1duf/my-first-repo.git
cd my-first-repo
ls                            # files are back
```

## Part 11 - Full workflow redo

```bash
cd ..
rm -rf my-first-repo                     # + delete the repo on GitHub (Settings > Delete)
mkdir bash-installer && cd bash-installer
git init -b main
# write README.md
git add README.md
git commit -m "Add README"
git switch -c feature-install
# copy install.sh from before
chmod +x install.sh
git add install.sh
git commit -m "Add install script"
git switch main
git merge --no-ff feature-install -m "Merge feature-install into main"
git branch -d feature-install
git remote add origin https://github.com/Adri1duf/bash-installer.git
git push -u origin main
```

## Reflection

1. **Why version control?** You keep every version of the project, you can go back when something breaks, see who changed what, and several people can work on the same code without overwriting each other.
2. **Staging vs committing:** staging (`git add`) chooses which changes go in the next snapshot; committing (`git commit`) actually saves that snapshot in the history.
3. **When to commit?** Each time a small piece of work is done and working (a fix, a function, a file). Small and frequent commits make it easy to find which change broke something.
4. **`git init` vs `git clone`:** `init` creates a new empty repo in the current folder; `clone` copies an existing remote repo (files + full history) and links it to the remote.
5. **Good commit messages:** the history becomes readable. "Fix null pointer in login handler" tells you what happened, "updates" tells you nothing when you need to find a bug three months later.
6. **Branches:** separate lines of work, so you can develop or test something without touching the working code on `main`.
7. **New branch instead of main:** for any new feature, bug fix or experiment, and always when working with other people. `main` should stay production-ready.
