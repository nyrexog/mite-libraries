# 🐍 Mite Programming Language

**Mite — Your Code, Your Language.**

Mite is a custom programming language powered by Python as its backend. It introduces its own syntax, commands, library system and runtime while using Python to execute translated code.

## 🚀 Overview

Mite is designed to make programming simple through custom commands and installable libraries.

- Custom `.mll` programming files.
- Custom `.mlb` library definition files.
- Python-powered execution engine.
- GitHub-based library distribution.
- Automatic Mite-to-Python translation.
- Custom commands and syntax.
- Extensible library ecosystem.

## 📁 File Formats

| Extension | Purpose |
|---|---|
| `.mll` | Mite program files |
| `.mlb` | Mite library and command definition files |
| `.py` | Python backend and generated runtime code |

## 📦 Library System

Mite uses a GitHub-based library system.

Official and community libraries can be hosted in GitHub repositories and installed into the local Mite installation.

Default Windows installation:

```text
C:\Program Files\Mite\
│
├── Mite.exe
├── Engine\
├── Libraries\
│   ├── Core\
│   ├── Discord\
│   └── Web\
├── PyFile\
└── Config\
```

User-specific temporary files can be stored in:

```text
%LOCALAPPDATA%\Mite\PyFile\
```

## 🧩 Library Definition Example

Example: `Discord.mlb`

```text
FileType(LIBRARY)

described(
    Name: "Discord"
)

ForCommands("Commands.mlb")
```

## ⚙️ Command Definition Example

Example: `Commands.mlb`

```text
FileType(CMDS)

NameFile("Discord.mlb")

Command(
    Name: "send",
    Description: "Send a Discord message",
    Syntax: "send(channel, message)",
    Backend: "discord_send_message"
)
```

## 💻 Example Mite Program

Example: `Hello.mll`

```text
FileType(MITE)

tag(
    Name: "Hello World"
)

print("Hello from Mite!")

let name = "Developer"

print(name)
```

## 🔄 How Mite Works

1. The user creates a `.mll` file.
2. Mite reads the source code.
3. The interpreter parses Mite commands.
4. Installed libraries are loaded.
5. Mite translates supported commands into Python.
6. A temporary Python file is generated.
7. Python executes the generated program.
8. Temporary files are cleaned up.

## 🛠️ Development

Mite is being developed using Python.

Planned components:

- Mite Interpreter
- Mite Parser
- Mite Translator
- Mite Runtime
- Library Manager
- GitHub Library Installer

## 🗺️ Roadmap

- [x] Define Mite file extensions
- [x] Design the library definition format
- [x] Design the command definition format
- [ ] Build Mite 0.1 interpreter
- [ ] Implement `.mll` execution
- [ ] Implement `.mlb` library loader
- [ ] Build GitHub library installer
- [ ] Add Discord library
- [ ] Add custom Windows file association
- [ ] Develop Mite package manager
- [ ] Build Mite code editor

## 🔐 Security

Mite libraries may contain executable Python backend code.

Only install libraries from trusted sources. Library installation and execution should use appropriate validation and security controls.

## 📜 License

Choose a license before distributing Mite publicly.

---

**Mite Programming Language**

*Your Code. Your Commands. Your Language.*
