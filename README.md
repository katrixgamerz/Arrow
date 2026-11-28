# Arrow
A simple discord bot code , easy to use.


#  My Discord Bot – Your Simple Server Assistant

Meet **Arrow**, a custom-built Discord bot designed to make server management easier and provide useful commands for everyday server activities.

Built using **Python** and the `discord.py` library, this bot combines simple utility features with moderation commands in one easy-to-use package. It supports both traditional prefix commands (`!`) and modern Discord slash commands (`/`), giving server members flexibility in how they interact with it.

## ✨ Features

### 💬 1. Say Command
The bot can send messages on your behalf using the `!say` command. This is useful for announcements, information, and other server messages. It also prevents unwanted mass mentions.

**Example:**
`!say Welcome to our server!`

### ⚠️ 2. Warning System
Moderators can use the warning command to remind members about server rules and guidelines.

**Example:**
`!warn @member Please follow the server rules.`

The bot sends a warning notification along with the reason provided by the moderator.

### ⏳ 3. Timeout System
The bot includes a timeout command that allows authorized moderators to temporarily restrict a member's ability to participate in the server.

**Example:**
`!timeout @member 10 Spamming`

The duration is specified in minutes, with support for timeouts up to 28 days.

### ✅ 4. Remove Timeout
Moderators can remove an existing timeout when a member is allowed to participate again.

**Example:**
`!untimeout @member`

### 📖 5. Help Command
Not sure which commands are available? Simply use:

`!helpbot`

The bot displays an organized help embed containing its available commands and descriptions.

## ⚙️ Technical Details

- **Programming Language:** Python
- **Library:** discord.py
- **Command Prefix:** `!`
- **Slash Commands:** Supported
- **Environment Variables:** python-dotenv
- **Moderation Permissions:** Manage Messages and Moderate Members
- **Command Synchronization:** Automatic slash-command synchronization during startup

## 🔐 Permissions and Safety

My Discord Bot uses permission checks to ensure that moderation commands are available only to authorized users. It also checks the bot's permissions before performing moderation actions.

The bot is designed to provide useful server-management functionality without unnecessary destructive features.

## 🚀 Easy to Use

Invite the bot to your Discord server, grant the required permissions, and start using its commands.

Whether you need a simple announcement tool, member warnings, timeouts, or a quick command guide, My Discord Bot brings these useful features together in one place.

**Thank you for checking out My Discord Bot! ❤️**

More features and improvements may be added in future updates.
