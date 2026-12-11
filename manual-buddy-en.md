# Buddy: Complete Manual for Installation and Free Chat

**A professional guide to using Buddy on Android: installation, setup, free chat with local and cloud models, connecting to your computer, and troubleshooting.**

| | |
|---|---|
| **Manual version** | 1.0 |
| **Date** | December 11, 2026 |
| **Buddy version covered** | 2.7.1 (F-Droid, December 10, 2026) |
| **Language** | English |
| **Authorship** | Prepared by Valente Isidro with the help of Muse, for the community |
| **Manual license** | Free to share and adapt; please credit the source |
| **Buddy license** | Apache License 2.0 (open source) |

> **Version note.** Buddy's F-Droid page shows version **2.7.1** (updated December 10, 2026). The project's README still shows the status line "2.6, early". This manual takes 2.7.1 as the reference version and notes differences where they exist. If your phone shows a different version, menus may differ slightly.

> **Who this is for.** Anyone who wants to use AI agents on their Android phone for free, with free models or with a model running on their own computer. You do not need to know how to program. The steps are numbered, with one action per step.

---

## Contents

1. [What Buddy is](#1-what-buddy-is)
2. [Requirements](#2-requirements)
3. [Installation](#3-installation)
4. [First setup](#4-first-setup)
5. [Free chat: every route](#5-free-chat-every-route)
6. [Using the agents and the floating bubble](#6-using-the-agents-and-the-floating-bubble)
7. [Connecting Buddy to a computer](#7-connecting-buddy-to-a-computer)
8. [Troubleshooting](#8-troubleshooting)
9. [Security and privacy](#9-security-and-privacy)
10. [Frequently asked questions](#10-frequently-asked-questions)
11. [Sources and version history](#11-sources-and-version-history)

**Conventions used in this manual**

- Menu paths are written like this: **Settings → API keys → Add API key**.
- Terminal commands are shown in code blocks. Copy them exactly.
- Write `<YOUR-PC-IP>` in place of your computer's real address (for example, `192.168.1.100`).
- **Never** type `localhost` in Buddy to connect to your computer: on the phone, `localhost` means the phone itself, not the PC.
- API keys are shown as `<YOUR-KEY>`. Never share a real key or publish it on the internet.

---

## 1. What Buddy is

Buddy is a free, open-source Android app that puts AI agents in a **floating chat bubble** over your apps. You type or say what you want, and the agent reads the screen, taps buttons, and types for you. Before anything is sent, posted, bought, or deleted, Buddy asks for your permission with an approval card.

The agents run **inside the app**, in a small Linux (Alpine, via proot) installed by Buddy on the phone. They do not need a PC, root, or adb to work. Buddy uses Android's accessibility service — the same kind of permission screen readers use — and gives the phone tools to the agent through a local MCP server on `127.0.0.1`.

**Agents Buddy can run:**

| Agent | What you need |
|---|---|
| Claude Code | Your Claude plan |
| Codex | Your ChatGPT plan |
| OpenCode | Nothing: its free models need no account |
| Antigravity CLI | Your Google account (has a free plan) |
| Grok Build | Your Google or X account |
| GitHub Copilot CLI | Your GitHub Copilot plan (Copilot Free works too) |
| Pi | The plan or API key you connect to it |

Buddy is an independent project. It is not made by Anthropic, OpenAI, Google, xAI, or GitHub, and is not affiliated with them. Buddy has no servers of its own and no paid tiers: the app is free, and the agent uses your plan's limits, or nothing at all with OpenCode's free models or Antigravity's free plan.

**What Buddy can do:**

- Use your apps: messages, shopping, smart home, settings, anything on screen.
- Ask first: Approve, Deny, or Change before anything is sent, posted, bought, or deleted.
- Show you how: "show me how to turn on dark mode" points at each step and waits for your tap.
- Act on notifications: for example, reply to a customer on WhatsApp with your opening hours, with your permission.
- Voice: talk to it and have replies read aloud.
- Background mode: the agent works in your apps on a screen of its own that you don't see, while you keep using your phone.
- Teams: several agents in one chat, each on its own agent and model.
- Background browser: web pages in a browser inside Buddy without taking over your screen, even while the phone is locked.
- Routines: save the steps of a task the agent already did and run them again in seconds.
- Computer: see your chats, cards, files, and the phone's screens in a browser on your computer, over Tailscale.
- Files: browse Buddy's Linux, upload files of any size from the phone or your computer, and take out what the agents made.
- Build apps: with Linux tools turned on in a chat, "make me a calculator app" builds a real APK on the phone.

[DIAGRAM: system architecture overview — A block diagram showing, from left to right: (1) the Android phone with Buddy's floating bubble at the top of the screen; (2) inside the phone, a box labeled "Alpine Linux (proot)" containing the agents Claude Code, Codex, OpenCode, Antigravity, Grok, Copilot, and Pi; (3) below it, the "accessibility service" connected to a "local MCP server on 127.0.0.1" with the phone tools (read screen, tap, type, open apps); (4) to the right, three external destinations with arrows: each provider's cloud (Anthropic, OpenAI, Google, xAI, OpenCode, OpenRouter), the user's computer with Ollama or LM Studio (port 11434 or 1234), and the computer with Tailscale to view chats. Each arrow must carry a label: "your plan or key", "local model, nothing goes to the cloud", and "Tailscale, no account or server".]

---

## 2. Requirements

### 2.1 Phone

| Requirement | Detail |
|---|---|
| System | Android 11 or newer, 64-bit |
| Account | Depends on the agent: Claude, ChatGPT, or Google for paid agents; no account for OpenCode's free models |
| Battery | On some brands, set Buddy's battery use to **Unrestricted** so Android does not close it in the background |
| Key permission | Buddy's accessibility service (turned on in the setup guide) |
| Optional permission | Display over other apps (for the floating bubble) |

### 2.2 On-phone model (optional)

Buddy can download a model onto the phone itself: Gemma 4 or Qwen3.5, **1.2–5.2 GB**. It runs with llama.cpp, offline, in lite mode (a short prompt and about a dozen tools). In the project's own tests, a powerful phone (OnePlus 12) reads about 2,000 tokens per second and writes about 24 per second: fine for simple requests such as the battery level or a timer, not reliable for long tasks.

**Hardware warning.** A local model needs free RAM to load. On a low-end phone (for example, 3.5 GB of total RAM with most of it in use), the on-phone model runs slowly or does not fit. In that case, use a free cloud model (chapter 5.1, 5.2, or 5.5) or a model on your computer (chapter 5.3 or 5.4).

### 2.3 Computer (optional, only for local models)

| Requirement | Detail |
|---|---|
| System | Windows 10/11, macOS, or Linux |
| Software | Ollama (ollama.com) or LM Studio (lmstudio.ai), or the llama.cpp server |
| Network | Phone and computer on the same Wi-Fi, or connected via Tailscale |
| Recommended model | Qwen3 4B for a normal laptop; Qwen3 8B if the computer has more memory or a graphics card |

---

## 3. Installation

Buddy **is not on Google Play** for production: Google Play rejected the app because its policy does not allow apps that use accessibility to carry out tasks. There are two official install methods. Both install the same app, with the same signature, so you can switch between them without reinstalling.

[DIAGRAM: installation methods flowchart — A vertical flowchart with three branches from a starting node "I want to install Buddy": branch A "F-Droid (recommended)": install the F-Droid client → search for Buddy → Install → automatic updates; branch B "Direct APK (GitHub)": open Releases → download buddy.apk → allow installing unknown apps → open the APK → it updates itself; branch C "Google Play": a box marked with a red X and the text "Not available for production (rejected over accessibility policy); a closed-testing link exists, not recommended". At the end, branches A and B converge on "Buddy installed → setup guide".]

### 3.1 Method A — F-Droid (recommended)

F-Droid is an open-source app store. Each version reaches F-Droid a few days after GitHub, and F-Droid updates it for you.

1. Open the phone's browser and go to **f-droid.org**.
2. Download and install the F-Droid client app.
3. Open F-Droid.
4. Search for **Buddy**.
5. Open the "Buddy" listing (package `app.buddy.assistant`).
6. Tap **Install**.
7. When it finishes, tap **Open**.

### 3.2 Method B — Direct APK from GitHub

The APK updates itself. Install the new version over the old one: chats, settings, and sign-ins are kept.

1. Open the phone's browser and go to **github.com/ghorbelhamdi/buddy-android**.
2. Tap **Releases** on the right side of the page.
3. Open the latest release.
4. Download the **buddy.apk** file.
5. When the browser asks, allow **installing unknown apps** from that browser.
6. Open the downloaded file and tap **Install**.
7. When it finishes, tap **Open**.

**If the install is blocked or "Restricted setting" appears.** Android blocks some permissions for apps installed outside app stores. Buddy documents this case in its "Setup in detail" guide (in the repository, `docs` folder). Do not disable system protections without reading that guide.

### 3.3 Method C — Google Play (not available)

Google Play rejected Buddy for production. A closed-testing link exists, but it is not a recommended route and was not verified for this manual. Use F-Droid or the GitHub APK.

### 3.4 Updating Buddy

- **From the APK:** install the new version over the old one. **Do not uninstall first**, or you will lose your chats and settings.
- **From F-Droid:** F-Droid updates the app for you.
- **From inside the app:** you can ask Buddy to update itself ("update yourself").
- **With Obtainium:** you can also track GitHub releases with Obtainium.

---

## 4. First setup

When you open Buddy for the first time, a **setup guide** opens and walks you through it step by step. The guide has 5 checklist items (the app shows 5/5 when complete). If you close it, you can open it again from **Settings → the setup card → Open the step-by-step guide**.

### 4.1 Guide steps

1. **Pick your agent.** Tap the agent you want to use first. If you have no paid plan, pick **OpenCode**: its free models need no account.
2. **Turn on the accessibility service.** Tap the step and Android takes you to **Settings → Accessibility**. Find **Buddy** in the list of services and turn it on. This permission is what lets Buddy read the screen and tap for you.
3. **Allow the floating bubble.** If Android asks, allow Buddy to display over other apps. Without this permission the bubble does not appear.
4. **Install the agent and sign in.** Buddy installs the chosen agent inside its Linux. If the agent is paid (Claude Code, Codex, Antigravity, Grok, Copilot), sign in with your account or plan when asked. Free OpenCode asks for nothing.
5. **Try a first task.** Type something simple, for example: "what is my battery level?" If the agent answers, setup is complete.

### 4.2 Battery setting (important on Samsung and other brands)

On some phones, Android closes apps in the background to save battery. If Buddy stops on its own, do this:

1. Open the phone's **Settings**.
2. Go to **Device care → Battery → Background usage limits** (the exact name changes by brand).
3. Find **Never sleeping apps**.
4. Tap **+**, choose **Buddy**, and tap **Add**.

You can also set Buddy's battery use to **Unrestricted** from **Settings → Apps → Buddy → Battery**.

### 4.3 Where the main settings are

| Setting | Path in Buddy |
|---|---|
| Choose agent and model | Open a chat and tap the agent or model name |
| Add an API key | **Settings → API keys → Add API key** |
| Add a local model or a server | **Settings → Agents and models → Add a connection** |
| See chats on the computer | **Settings → Other devices** |
| Phone tools in your own sessions | **Settings → Phone tools in your own sessions** |
| Reopen the setup guide | **Settings → setup card → Open the step-by-step guide** |

---

## 5. Free chat: every route

Buddy costs nothing. Free chat works six ways. All of them are verified. Start with route 5.1: it is the fastest.

### 5.1 Route 1 — OpenCode free models (easiest, 2 minutes)

No account, no extra install, no key needed.

1. Open Buddy on the phone.
2. Tap **+ New chat**.
3. For the agent, choose **OpenCode**.
4. For the model, choose one that says **free**.
5. Type your message and chat.

**Limits.** Free models have usage limits and get busy when many people use them. If one day it says you reached the limit, wait a while or switch to another free model.

**If "Model unavailable" appears.** It means that free model is busy right now. It is not a problem with your phone. Tap the model name, choose another free model, and type "Hello" to test. If two or three fail, wait about 15 minutes and try again.

### 5.2 Route 2 — Antigravity free plan (with your Google account)

Antigravity is Google's agent (Gemini) and has a free plan.

1. Open Buddy on the phone.
2. Tap **+ New chat**.
3. For the agent, choose **Antigravity**.
4. Sign in with your Google account when asked.
5. Type your message and chat.

### 5.3 Route 3 — Ollama on your computer (private chat, nothing goes to the cloud)

The model runs on your computer. Free and private, but the computer must be on and running Ollama. Works on Windows, macOS, and Linux.

#### A. On the computer: install Ollama and download a model

**Windows:**

1. Go to **ollama.com** and download Ollama for Windows. Install it.
2. Open a terminal: press the Windows key, type `cmd`, and press Enter.
3. Download a small model. Type this and press Enter:
   ```
   ollama pull qwen3:4b
   ```
4. Wait for the download to finish.
5. So the phone can reach Ollama, type these two commands in the same terminal, one at a time:
   ```
   setx OLLAMA_HOST "0.0.0.0"
   setx OLLAMA_CONTEXT_LENGTH "49152"
   ```
   The first allows connections from other devices. The second gives the model a 48,000-token context, which is the minimum Buddy's official documentation recommends for OpenCode (with less, the model can fail before the first answer).
6. Quit Ollama completely: right-click its icon next to the clock and click **Quit**.
7. Open Ollama again from the Start menu. This applies the changes.
8. Allow port 11434 through Windows Firewall: open **Windows Defender Firewall → Allow an app** or create an inbound rule for TCP port 11434. Without this, the phone cannot connect even if everything else is right.
9. Find the computer's address on the Wi-Fi. In the same terminal type:
   ```
   ipconfig
   ```
10. Find the **IPv4 Address** line. Write down that number, something like `192.168.1.100`.

**macOS:**

1. Go to **ollama.com** and download Ollama for Mac. Install it.
2. Open the Terminal.
3. Download the model:
   ```
   ollama pull qwen3:4b
   ```
4. Type these two commands:
   ```
   launchctl setenv OLLAMA_HOST "0.0.0.0:11434"
   launchctl setenv OLLAMA_CONTEXT_LENGTH "49152"
   ```
5. Quit Ollama completely and open it again.
6. Find the Mac's IP address in **Settings → Wi-Fi → Details**, or type in the Terminal:
   ```
   ipconfig getifaddr en0
   ```

**Linux:**

1. Install Ollama from **ollama.com** (or with the install command on the official page).
2. Download the model:
   ```
   ollama pull qwen3:4b
   ```
3. Type:
   ```
   sudo systemctl edit ollama.service
   ```
4. In the editor, add these two lines under `[Service]`:
   ```
   Environment="OLLAMA_HOST=0.0.0.0:11434"
   Environment="OLLAMA_CONTEXT_LENGTH=49152"
   ```
5. Save, then type:
   ```
   sudo systemctl daemon-reload
   sudo systemctl restart ollama
   ```
6. Find the IP address with:
   ```
   hostname -I
   ```

#### B. In Buddy (on the phone)

1. Open Buddy.
2. Go to **Settings → Agents and models → Add a connection**.
3. Choose **Servers** and then **Ollama**. (You can also use the guide: pick **Local model** in the setup guide and Buddy prepares OpenCode with your server.)
4. For the address, type the computer's address with the port. For example:
   ```
   http://192.168.1.100:11434
   ```
   Replace `192.168.1.100` with your number. **Do not type `localhost`.**
5. Leave the key **empty**.
6. Open a new chat with **OpenCode** and choose the Ollama model.

**What to expect.** In the project's own tests (a PC with an RTX 2060 Super, 8 GB), Qwen3 8B and Qwen3 4B handle simple one-step requests well, such as the battery level or the phone's status. Multi-step tasks on the screen are another matter: in a calculator test, the 4B model tapped the wrong buttons and then said it had worked. For real tasks, use a bigger model that is good at tool calling. The first answer in a chat takes longest, because the model first reads about 13,000 tokens of instructions and tool descriptions.

**Security.** Ollama has no password. Only expose port 11434 on a network you trust (your home). Never open it to the internet.

### 5.4 Route 4 — LM Studio on your computer (the easiest local route, all buttons)

Same idea as Ollama, but with almost no commands: nearly everything is done with buttons. Works on Windows, macOS, and Linux.

#### A. On the computer

1. Go to **lmstudio.ai** and download LM Studio. Install it.
2. Open it and search for a model. Type `Qwen3 4B` in the search box and download it.
3. Load the model: click **Load** next to the downloaded model.
4. Go to the **Developer** tab (called **Server** in older versions) and click **Start Server**. The port is `1234`.
5. **So the phone can connect:** by default the server only listens on your own computer. In the server settings (**Server Settings**), turn on the option to serve on the local network. Before opening it to the network, turn on **API tokens** in those same settings, so not just anyone can use your computer.
6. Find the computer's address the same way as in route 3: on Windows type `ipconfig` in a terminal and note the **IPv4 Address**; on macOS, in **Settings → Wi-Fi → Details**; on Linux, with `hostname -I`.

#### B. In Buddy (on the phone)

1. Open Buddy.
2. Go to **Settings → Agents and models → Add a connection**.
3. Choose **Servers** and then **LM Studio**.
4. For the address, type the computer's address with the port. For example:
   ```
   http://192.168.1.100:1234
   ```
   Replace `192.168.1.100` with your number. **Do not type `localhost`.**
5. Leave the key **empty** (unless you turned on API tokens in LM Studio; in that case, type the token).
6. Open a new chat with **OpenCode** and choose the LM Studio model.

### 5.5 Route 5 — OpenRouter (free cloud models, with a free key)

OpenRouter is a service that puts models from many providers behind a single key. Its `:free` models cost nothing. It needs internet.

**Official limits for free models (verified December 2026):**

| Credits purchased on the account | Requests per minute | Requests per day |
|---|---|---|
| Less than 10 credits | 20 | 50 |
| 10 credits or more | 20 | 1,000 |

Free models cost $0. The free-model list changes every few weeks: check the current list at `openrouter.ai/models?max_price=0` before choosing. The key starts with `sk-or-v1-` and is shown **only once** when created.

#### A. Create the free key

1. Open the browser and go to **openrouter.ai**.
2. Create an account or sign in with Google.
3. Open the keys page: **openrouter.ai/keys**.
4. Click **Create Key**.
5. Give it a name that says where you will use it, for example `Buddy`.
6. **Set a spending limit on the key.** OpenRouter recommends a limit on every key, so a leaked key or a runaway agent cannot spend your whole balance. You can set the limit to $0 if you will only use free models.
7. Copy the key **right now**. You will not be able to see it again. Do not share it with anyone or paste it in any public chat.

#### B. In Buddy (on the phone)

1. Open Buddy.
2. Go to **Settings → API keys → Add API key**.
3. Choose **OpenRouter**.
4. Paste your key.
5. Open a new chat with **OpenCode** and choose a model that says **:free**.

If the key does not work, check that you copied it completely (it starts with `sk-or-v1-`) and that it has no spaces at the start or end.

### 5.6 Route 6 — Model inside the phone

Buddy can also download a model onto the phone itself and run it offline.

1. Open Buddy.
2. Go to **Settings → Agents and models → Add a connection → This phone**.
3. Download **Gemma 4** or **Qwen3.5** (1.2–5.2 GB, depending on the model).
4. Wait for the download to finish.
5. Open a new chat and choose the phone model.

**What to expect.** Chats with the phone model use lite mode: a short prompt and about a dozen tools. It works for simple one-step requests. For long tasks, use OpenCode's free models (route 5.1) or Antigravity's free plan (route 5.2) instead. On phones with little RAM (for example, 3.5 GB total), the local model is slow and only good for very simple things. Do not start here.

### 5.7 Which route should I choose?

| Your situation | Recommended route |
|---|---|
| I want to chat today, installing nothing else | 5.1 OpenCode free |
| I have a Google account and want Gemini's free plan | 5.2 Antigravity |
| I want full privacy and I have a computer | 5.4 LM Studio (buttons) or 5.3 Ollama (commands) |
| I want many free models with one key | 5.5 OpenRouter |
| I want to chat with no internet | 5.6 On-phone model (only if the phone has RAM to spare) |
| I have a GitHub Copilot plan | Copilot CLI in Buddy (Copilot Free works too) |

[DIAGRAM: free-chat options decision flowchart — A flowchart starting with the question "Do you want free chat in Buddy?" branching on yes/no questions: "Is a computer on?" → yes: "Buttons or commands?" → buttons: LM Studio (route 5.4); commands: Ollama (route 5.3); no: "Do you have a Google account?" → yes: Antigravity (route 5.2); no: "Do you want one key with many models?" → yes: OpenRouter (route 5.5); no: free OpenCode (route 5.1). A separate branch below: "No internet?" → on-phone model (route 5.6), with a warning: "only if the phone has RAM to spare". Each end node shows the approximate time needed and what it requires.]

---

## 6. Using the agents and the floating bubble

### 6.1 The bubble

1. Open Buddy. The floating bubble appears over your apps.
2. Tap the bubble to open the chat.
3. Type or say what you want, for example: "reply to Sam that I'm running late" or "add a Switch 2 to my Amazon cart".
4. The agent reads the screen, taps, and types for you.
5. When the agent is about to send, post, buy, or delete something, an **approval card** appears. Tap **Approve**, **Deny**, or **Change**.

You can drag the bubble to move it. To hide it, drag it down or close it from Buddy's notification.

### 6.2 Switching agent or model

1. Open a chat.
2. Tap the agent or model name at the top.
3. Choose another agent (Claude Code, Codex, OpenCode, Antigravity, Grok, Copilot, or Pi) or a different model.
4. Each chat can have its own agent and model.

**Auto mode (version 2.7.0 and newer).** Buddy can pass your message through several free agents, one after another: if one is busy, the message goes to the next. You choose the order. Useful when free models are busy.

### 6.3 Advanced features

- **Show me how.** Ask "show me how to turn on dark mode": Buddy points at each step and waits for your tap.
- **Notification rules.** "When a customer asks on WhatsApp, reply with our opening hours": Buddy acts only with your permission, with a countdown you can stop, or right away.
- **Teams.** Several agents in one chat, each on its own agent and model ("Claude Code leads, Codex builds, Pi checks"). Pick a shape (leader + workers, pipeline, doer + checker) and the chat's agent leads.
- **Routines.** "Save that as a routine": the steps of a task the agent already did repeat in seconds from Settings, with blanks for what changes (a name, a time).
- **Background browser.** Web pages inside Buddy without taking over your screen, even while the phone is locked. Buddy marks what you need to do yourself (sign in, a captcha) and never types your passwords.
- **Voice.** Talk to Buddy and hear replies read aloud.
- **Build apps.** Turn on Linux tools in a chat and ask "make me a calculator app": Buddy builds a real APK on the phone and, in the GitHub version, installs it too.
- **Files.** Browse Buddy's Linux, upload files of any size from the phone or your computer, and take out what the agents made. You can give a chat a project folder to work in.

---

## 7. Connecting Buddy to a computer

There are three ways to connect Buddy to a computer. They are different: do not confuse them.

[DIAGRAM: phone-to-computer connection — A diagram with the Android phone running Buddy on the left and a laptop computer on the right, joined by a central cloud labeled "Tailscale (private network)". Three numbered arrows run between them: (1) "View chats in the browser" — from the phone to the laptop, labeled "Settings → Other devices, no account or server"; (2) "The phone as an MCP server" — from the laptop to the phone, labeled "buddy-phone-bridge, per-install token"; (3) "The laptop as a model server" — from the laptop to the phone, labeled "Ollama :11434 or LM Studio :1234, use the IP, never localhost". Below, a note: "Arrows 1 and 2 use Tailscale. Arrow 3 works on the same Wi-Fi or over Tailscale".]

### 7.1 See the same chats on the computer (over Tailscale)

Your chats, cards, files, and the phone's screens appear in a browser on the computer, straight from the phone over Tailscale. No account, no server. Agents can also run commands on your computer over SSH, each one approved first.

1. Install **Tailscale** on the phone (from F-Droid or Google Play) and on the computer (from tailscale.com).
2. Sign in with the **same account** on both devices.
3. **Approve the device** when Tailscale asks (on the Tailscale admin page).
4. In Buddy, go to **Settings → Other devices**.
5. Open the address Buddy shows you in the computer's browser.
6. You will see the same chats, with the approval cards.

### 7.2 Use the phone's tools from your own sessions on the computer

The same phone tools (read screen, tap, type) can be used as a local MCP server for your own Claude Code, Codex, OpenCode, Antigravity, Grok, Copilot, or Pi sessions on the computer, or over stdio with `mcp-bridge`.

1. In Buddy, go to **Settings → Phone tools in your own sessions**.
2. Open **Phone tools on Tailscale** to see your install's address and token.
3. On your computer, add the MCP server with the `buddy-phone-bridge` package. Example for Claude Code:
   ```
   claude mcp add buddy-phone-tools -e 'BUDDY_URL=<BUDDY_URL>' -e 'BUDDY_TOKEN=<your-token>' -- npx -y buddy-phone-bridge@1.3.0
   ```
4. Replace `<BUDDY_URL>` and `<your-token>` with the values Buddy shows. Never share the token.

> Note: this method uses community documentation (the `buddy-phone-bridge` package). If the package version has changed, check the project's current documentation on GitHub.

### 7.3 The computer as a model server

This is the same as routes 5.3 (Ollama) and 5.4 (LM Studio) in chapter 5: the model runs on your computer and Buddy on the phone uses it over the network. It works on the same Wi-Fi or over Tailscale. Remember: in Buddy, type the computer's IP address (`http://192.168.1.100:11434` or `http://192.168.1.100:1234`), never `localhost`, and leave the key empty (unless you turned on tokens in LM Studio).

---

## 8. Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| "Model unavailable" on a free OpenCode model | The free model is busy | Choose another free model; if two or three fail, wait about 15 minutes |
| Buddy cannot connect to Ollama or LM Studio | The computer is off, the server is not running, or you typed `localhost` | Check the computer is on, Ollama or LM Studio is running, and the address is the computer's IP (not `localhost`) |
| Connection refused with Ollama | Missing `OLLAMA_HOST=0.0.0.0`, or the firewall blocks the port | Repeat the steps in route 5.3, restart Ollama, and allow TCP port 11434 in the firewall |
| Connection refused with LM Studio | The server only listens on the computer itself | In LM Studio, turn on serving on the local network (Server Settings) and check the model is loaded and the server is on |
| "Model unavailable" on all models | Daily limit reached (for example, 50 requests per day on free OpenRouter) | Wait until the next day or switch to another free provider |
| The model answers very slowly | Small model on CPU, or weak Wi-Fi | Use a bigger cloud model or a free OpenCode model; move closer to the Wi-Fi |
| The agent taps the wrong buttons | The local model is too small for multi-step tasks | Use a bigger model that is good at tool calling, or a cloud model |
| The bubble does not appear | Missing permission to display over other apps, or the accessibility service is off | Turn on Buddy's accessibility service and the overlay permission in Settings |
| Buddy closes on its own | Android closes it for battery saving | Set Buddy's battery use to **Unrestricted** and add it to "Never sleeping apps" (chapter 4.2) |
| Install blocked or "Restricted setting" | Android blocks permissions for apps installed outside stores | Read the "Setup in detail" guide in Buddy's repository (`docs` folder) |
| The OpenRouter key does not work | Key copied incompletely or with spaces | Copy it again from openrouter.ai/keys; it must start with `sk-or-v1-`, with no spaces |
| Background mode does not turn on | Wireless debugging is not set up | Background mode is set up once with the phone's own wireless debugging, no computer; follow the steps Buddy shows |

---

## 9. Security and privacy

Read this whole chapter before giving permissions to an agent. An accessibility service is powerful.

### 9.1 What protects you in Buddy

- **Local only.** The phone tools listen on `127.0.0.1` with a random per-install token.
- **Buddy enforces the approvals, not the agent.** Messaging, shopping, and money apps start on a hard limit: Buddy itself stops on buttons like Send, Pay, and Delete until you approve them.
- **No passwords.** Buddy never types passwords, codes, or payment details; it hands them to you.
- **What leaves the phone:** only what the agent sends to its provider (Anthropic, OpenAI, Google, xAI, OpenCode's service, or the provider you connected) to answer you.

### 9.2 The main risk: prompt injection

A message or a web page could try to give the agent orders. On-screen text is treated as content, and the approval card is the backstop: **read the card before approving**. If the card says something different from what you asked for, tap **Deny**.

### 9.3 API keys

- **Never share a key.** A key is like a password: whoever has it can spend your balance.
- **Set a spending limit** on each key in the provider's panel (OpenRouter lets you set one when you create the key).
- **Save the key as soon as you copy it.** OpenRouter shows it only once.
- **Do not paste keys in public chats, forums, or repositories.** If a key leaks on GitHub, OpenRouter emails you, but you must revoke it right away.
- According to Buddy's own screen when adding a connection, keys are stored encrypted on the phone and agents never see them. (This is what the app shows; it was not verified in the project's public documentation.)

### 9.4 Local servers without a password

Ollama and LM Studio have no password by default. Only open them on a network you trust (your home). If you open LM Studio to your local network, turn on **API tokens** in the server settings first. Never expose port 11434 (Ollama) or 1234 (LM Studio) to the internet.

### 9.5 Downloads

Download Buddy only from GitHub (official releases) or F-Droid. Play Protect may flag the APK as harmful because an accessibility app with SMS-reading permission looks like banking malware; Buddy no longer asks for the SMS permission, but only download from the official sources.

### 9.6 What Buddy does not do

Buddy does not change Android system settings, does not turn on debugging for you, does not fix other services on the phone, and does not operate other apps' screens beyond what it does through its accessibility service. If something in the system is not working (for example, a service that restarts on its own), fix it in the phone's settings, not with Buddy.

---

## 10. Frequently asked questions

**How much does Buddy cost?**
Buddy is free. The agent uses your plan's limits, or nothing at all with OpenCode's free models (no account) or Antigravity's free plan (Google account).

**Is there Buddy for iPhone?**
No. iOS does not let one app operate other apps.

**Which phones work?**
Android 11 or newer, 64-bit. On some brands, set Buddy's battery use to **Unrestricted**.

**Do I need a computer, adb, or root?**
No. Everything works on the phone. A computer is only needed if you want to run the model on it.

**Which agent do I use for free chat?**
OpenCode with its free models (no account), Antigravity with Google's free plan, or Copilot Free. If you want many models with one key, OpenRouter.

**Does it work without internet?**
Only with a model inside the phone (route 5.6) or with a model on your computer over local Wi-Fi (routes 5.3 and 5.4). Free cloud models need internet.

**Can Buddy fix my phone or change its settings?**
No. Buddy operates apps through the screen. It does not change system settings or repair phone services.

**Where are my chats stored?**
On the phone, inside Buddy. You can export a chat as a JSON file and restore it later.

**Can I see the same chats on my computer?**
Yes, over Tailscale: **Settings → Other devices** (chapter 7.1).

**What do I do if a free model says "Model unavailable"?**
Choose another free model. If several fail, wait about 15 minutes: free models get busy.

**Is it safe to give Buddy the accessibility service?**
The accessibility service can see the screen and tap for you. Buddy is open source (Apache 2.0) and Buddy enforces the approvals, not the agent. Read the approval cards and do not approve anything you did not ask for. Read chapter 9 in full.

**Can I contribute to the project?**
Yes: bug reports, ideas, translation fixes, and code are welcome. For code, start by opening an issue on GitHub. The project is at `github.com/ghorbelhamdi/buddy-android`.

---

## 11. Sources and version history

### 11.1 Sources consulted (December 11, 2026)

| Source | Address | What was verified |
|---|---|---|
| Buddy — official README (GitHub) | github.com/ghorbelhamdi/buddy-android | Agents, requirements, installation, local models, computer over Tailscale, security, cost, updating |
| Buddy — official website | ghorbelhamdi.github.io/buddy-android | General description and demo |
| Buddy — F-Droid | f-droid.org/packages/app.buddy.assistant | Version 2.7.1, install channels |
| Buddy — Fossdroid | fossdroid.com/a/buddy.html | Version 2.7.1, updated December 10, 2026 |
| Buddy — author's articles (dev.to) | dev.to/ghorbelhamdi (two articles) | Project history, distribution, Play Protect, local model with llama.cpp |
| Ollama — docs and guides | ollama.com | `OLLAMA_HOST`, port 11434, `setx` on Windows, firewall |
| LM Studio — docs and guides | lmstudio.ai | Local server, port 1234, Developer tab, network access and API tokens |
| OpenRouter — docs and guides | openrouter.ai | Keys (`/keys`), `:free` models, limits 20/min and 50/1,000 per day, `sk-or-v1-` prefix |
| Earlier short manual | (internal manual, December 10, 2026) | Ollama/LM Studio/OpenRouter routes already verified for Buddy |

### 11.2 Version history of this manual

| Version | Date | Changes |
|---|---|---|
| 1.0 | December 11, 2026 | First professional edition. Buddy 2.7.1. Chapters 1–11. |
| 0.1 | December 10, 2026 | Short manual in Spanish with 4 free-chat routes (OpenCode, Ollama, LM Studio, OpenRouter) and the on-phone model. |

### 11.3 Verification notes

- Buddy's version was taken from F-Droid (2.7.1, December 10, 2026). The project's README still says "Status: 2.6, early": the README text lags behind published releases.
- The recommended Ollama context value in this manual is `OLLAMA_CONTEXT_LENGTH=49152` (48k), per Buddy's official README. The earlier short manual used 24576; the 48k value is the one the project recommends.
- The Google Play closed-testing link was not verified for this manual; Google Play rejected the production app and is not a recommended route.
- The statement that Buddy stores keys encrypted on the phone and that agents never see them comes from the app's own screen; it was not verified in the public documentation.
- Exact menu names in Buddy can change between versions. The paths in this manual match version 2.7.x.

---

*End of the manual. If this manual helped you, please share it: it is for the community.*
