# Common Git Errors

Git errors are easier to solve when you identify what Git is telling you before running another command. This guide covers three problems that commonly affect beginners: running Git outside a repository, a rejected push, and merge conflicts.

## Table of contents

- [1. `fatal: not a git repository`](#1-fatal-not-a-git-repository)
- [2. `failed to push some refs`](#2-failed-to-push-some-refs)
- [3. Merge conflicts](#3-merge-conflicts)

---

## 1. `fatal: not a git repository`

### Why it happens

Git prints this error when the current directory is not inside a Git working tree. A common cause is opening a terminal in the wrong folder and running a Git command there.

### How to fix it

1. Check your current directory:

   ```bash
   pwd
   ```

   In PowerShell, `Get-Location` shows the same information.

2. Change to the directory that contains your project:

   ```bash
   cd path/to/your/project
   ```

   If the path contains spaces, put it in quotes. For example:

   ```powershell
   cd "C:\Users\YourName\Projects\my project"
   ```

3. Check that Git recognizes the repository:

   ```bash
   git status
   ```

   You can also print the repository's root directory with:

   ```bash
   git rev-parse --show-toplevel
   ```

### What if this is a new project?

If the folder is not already a repository and you intend to start tracking it with Git, initialize it:

```bash
git init
```

**Important:** Do not run `git init` just to fix this error when working on an existing project. First navigate to the correct folder. Running `git init` in the wrong place can create an unintended nested repository.

---

## 2. `failed to push some refs`

### Why it happens

`failed to push some refs` is a summary message, not a diagnosis by itself. Read the lines immediately above it to find the actual reason.

One common cause is a **non-fast-forward rejection**: the remote branch contains commits that your local branch does not have. For example, another contributor may have pushed to the branch while you were working locally.

The output may look similar to this:

```text
! [rejected]        main -> main (non-fast-forward)
error: failed to push some refs to 'https://github.com/user/repository.git'
```

### How to fix a non-fast-forward rejection

The following steps assume that `origin` is the remote you want to push to and that you have permission to update the branch.

1. Check which branch you are on:

   ```bash
   git branch --show-current
   ```

2. Make sure your work is saved in a commit and your working tree is clean. Check with:

   ```bash
   git status
   ```

   Commit your changes, or stash them before continuing if needed.

3. Bring the remote changes into your local branch with rebase. Replace `<branch>` with the branch name from step 1:

   ```bash
   git pull --rebase origin <branch>
   ```

4. If the rebase finishes successfully, push again:

   ```bash
   git push origin <branch>
   ```

If Git reports conflicts during the rebase, resolve them by following [the merge-conflict steps below](#3-merge-conflicts). When the conflicts are resolved, continue with `git rebase --continue` rather than `git merge --continue`.

### Other possible causes

The same summary message can appear for reasons other than a non-fast-forward rejection. For example:

- **Authentication or permission error:** check that you are signed in with the correct account and have permission to push to the repository.
- **Protected branch:** the repository may require changes to be submitted through a pull request instead of a direct push.
- **Wrong remote or branch:** check the remote URLs with `git remote -v` and your current branch with `git branch --show-current`.

If this is the first time you are pushing a new local branch, you may need to set its upstream branch:

```bash
git push -u origin <branch>
```

**Important:** Do not use `git push --force` as a general fix. It can overwrite commits on the remote branch. Only use a force-push when you understand the consequences and are certain it is appropriate for that repository.

---

## 3. Merge conflicts

### What is a merge conflict?

A merge conflict happens when Git cannot automatically combine changes from different branches. This can happen when overlapping parts of a file have been changed differently, or when one branch deletes a file that another branch modifies.

A rejected push is **not** itself a merge conflict. A push may be rejected because the remote has commits you do not have. A conflict can occur later, when Git tries to integrate those commits with your work.

### How to identify a conflict

After Git reports a conflict, check the repository status:

```bash
git status
```

Git lists the files that need attention. Open each conflicted file and look for markers similar to these:

```text
Example: <<<<<<< HEAD
Example: =======
Example: >>>>>>> another-branch
```

The labels can vary depending on whether you are merging or rebasing. The markers show the competing versions; they are not part of the final file.

### How to resolve a conflict

1. Open a conflicted file and read the surrounding content so you understand both changes.
2. Decide what the final content should be. You can keep one version or combine both, as long as the result preserves the intended work.
3. Remove the conflict markers (`<<<<<<<`, `=======`, and `>>>>>>>`) and any unwanted text.
4. Save the file, then stage it to tell Git that the conflict is resolved:

   ```bash
   git add path/to/file
   ```

5. Check the status again:

   ```bash
   git status
   ```

6. Finish the operation that originally stopped:

   - If you were merging, run:

     ```bash
     git merge --continue
     ```

   - If you were rebasing, run:

     ```bash
     git rebase --continue
     ```

If more conflicts appear, repeat the same process until the operation completes.

### How to cancel the operation

If you want to abandon the operation instead of resolving the conflicts, use the matching command:

- Cancel a merge:

  ```bash
  git merge --abort
  ```

- Cancel a rebase:

  ```bash
  git rebase --abort
  ```

After resolving conflicts, review the result before committing or pushing. In particular, make sure that no required changes were accidentally removed.

---

## Further reading

- [Git documentation](https://git-scm.com/doc)
- [Pro Git: Basic Branching and Merging](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
- [GitHub Docs: Resolving a merge conflict](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts)
