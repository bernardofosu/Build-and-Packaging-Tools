# 🐧 Linux `$PATH` Guide — Run Commands From Anywhere

`$PATH` is a **colon-separated list of directories** the shell searches (from **left → right**) when you type a command. If an executable is inside any of those directories, you can run it by name from anywhere.

---

## 🔍 What’s inside `$PATH` by default?
Typical Ubuntu user PATH:
```
/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin:~/.local/bin
```
- **System bins:** `/bin`, `/usr/bin`
- **Admin bins:** `/sbin`, `/usr/sbin` (often on root’s PATH)
- **Local bins:** `/usr/local/bin`, `/usr/local/sbin` (for admin-installed tools)
- **Per-user bins:** `~/.local/bin` (for `pip --user`, `pipx`, etc.)

Show yours:
```bash
echo "$PATH"
printf '%s
' ${PATH//:/\n}   # one dir per line
```

---

## 🧭 Why some commands run “anywhere”
- Tools installed to **`/usr/local/bin`** or **`/usr/bin`** (e.g., `vault`) are already on `$PATH` → **runnable anywhere**.
- Apps under **`/opt/<app>/bin`** (e.g., `splunk`) are **not** on `$PATH` by default → must run with full path or add to `$PATH`.

Check what would run:
```bash
command -v vault
command -v splunk
```

Get the real binary path:
```bash
readlink -f "$(command -v vault)"
```

---

## ✅ Fixes for things outside `$PATH`

**Pick one:**

1) **Temporary (current shell only)**
```bash
export PATH="$PATH:/opt/splunk/bin"
splunk version
```

2) **Permanent (your user)**
```bash
echo 'export PATH="$PATH:/opt/splunk/bin"' >> ~/.bashrc
source ~/.bashrc
```

3) **System-wide (all users)**
```bash
echo 'export PATH="$PATH:/opt/splunk/bin"' | sudo tee /etc/profile.d/splunk.sh >/dev/null
```

4) **Symlink into a PATH dir (clean & simple)**
```bash
sudo ln -s /opt/splunk/bin/splunk /usr/local/bin/splunk
```

> After (4), `splunk` works everywhere without editing `$PATH`.

---

## 🔐 Executable & current directory notes
- Make scripts executable: `chmod +x ./mytool.sh`  
- Add a shebang (tell the kernel how to run it), e.g.:
  ```bash
  #!/usr/bin/env bash
  #!/usr/bin/env python3
  ```
- For security, **`.` (current directory) is not on `$PATH`**. That’s why you run `./script.sh` when you’re in the same folder.

---

## 👤 User installs & Python tools
- `pip install --user` puts scripts in **`~/.local/bin`**. Ensure it’s on your `$PATH`:
  ```bash
  echo 'export PATH="$PATH:$HOME/.local/bin"' >> ~/.bashrc && source ~/.bashrc
  ```
- **pipx** also drops shims in **`~/.local/bin`**; the actual tools live in `~/.local/pipx/venvs/<tool>/`.

---

## 🛠 Quick diagnostics
```bash
# Show PATH
echo "$PATH"
printf '%s
' ${PATH//:/\n}

# Where the shell would run a command from
command -v vault
command -v splunk
command -v python3

# Real path of an executable
readlink -f "$(command -v python3)"
```

---

## 🧠 Rules of thumb
- **OS-managed apps** → `/usr/bin` or `/usr/local/bin`
- **Your local 3rd‑party apps** → install under `/opt/<app>/bin` **and symlink** into `/usr/local/bin`
- **Per-user tools** → `~/.local/bin` on your `$PATH`
- **Don’t** add `.` to `$PATH` (security risk)
- **Order matters**: first matching dir wins (leftmost in `$PATH`)

---

Happy PATH-ing! 😄
