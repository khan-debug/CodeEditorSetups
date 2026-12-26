# Minimal Editor Setup (VSCodium & Sublime Text)



Automated dotfiles repository to sync **VSCodium** and **Sublime Text** configurations across Linux and Windows.



🔗 **Repository:** [khan-debug/VS-Code-Minimal-Setup](https://github.com/khan-debug/VS-Code-Minimal-Setup)



## 🚀 Quick Start



### VSCodium



**Linux:**

```bash

bash <(curl -s https://raw.githubusercontent.com/khan-debug/VS-Code-Minimal-Setup/main/setup.sh) codium

```



**Windows (PowerShell):**

```powershell

iex "& { $(irm https://raw.githubusercontent.com/khan-debug/VS-Code-Minimal-Setup/main/setup.ps1) } codium"

```



### Sublime Text



**Windows (PowerShell):**

```powershell

iex "& { $(irm https://raw.githubusercontent.com/khan-debug/VS-Code-Minimal-Setup/main/sublime.ps1) } sublime"

```

**Linux:**

```Terminal

bash <(curl -fsSL [https://raw.githubusercontent.com/khan-debug/CodeEditorSetups/main/setup_sublime.sh](https://raw.githubusercontent.com/khan-debug/CodeEditorSetups/main/setup_sublime.sh))

```


## 🛠️ Make It Your Own



1. **Clone & Reset Git:**

   ```bash

   git clone https://github.com/khan-debug/VS-Code-Minimal-Setup.git ~/VS-Code-Minimal-Setup

   cd ~/VS-Code-Minimal-Setup

   rm -rf .git && git init

   ```



2. **Update Repo URL:**

   Change `REPO_URL` in `setup.sh`, `setup.ps1`, and `sublime.ps1` to your repository URL.



3. **Export & Push:**

   ```bash

   codium --list-extensions > ~/VS-Code-Minimal-Setup/vscodium/extensions.txt

   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

   git add .

   git commit -m "chore: initial setup"

   git branch -M main

   git push -u origin main

   ```



## 📂 Structure



```text

.

├── setup.sh                 # Linux setup script (VSCodium)

├── setup.ps1                # Windows setup script (VSCodium)

├── sublime.ps1              # Windows setup script (Sublime Text)

├── vscodium/

│   ├── settings.json        # VSCodium settings

│   └── extensions.txt       # VSCodium extensions

└── sublime-text/

    └── Packages/            # Sublime Text themes & preferences

```



## 🔄 Updating Configurations



```bash

# Export latest VSCodium extensions

codium --list-extensions > ~/VS-Code-Minimal-Setup/vscodium/extensions.txt



# Commit and push changes

cd ~/VS-Code-Minimal-Setup

git add .

git commit -m "chore: update configs"

git push

```
