---
title: "Connect ChatGPT, Claude and Grok to OptiSigns Digital Signage with AI Connector"
slug: "connect-chatgpt-claude-and-grok-to-optisigns-digital-signage-with-ai-connector-56987330525587"
article_id: "56987330525587"
source_url: "https://support.optisigns.com/hc/en-us/articles/56987330525587-Connect-ChatGPT-Claude-and-Grok-to-OptiSigns-Digital-Signage-with-AI-Connector"
updated_at: "2026-12-15T17:56:17Z"
---

# Connect ChatGPT, Claude and Grok to OptiSigns Digital Signage with AI Connector

Article URL: https://support.optisigns.com/hc/en-us/articles/56987330525587-Connect-ChatGPT-Claude-and-Grok-to-OptiSigns-Digital-Signage-with-AI-Connector

Last updated: 2026-12-15T17:56:17Z

### In this article, we'll connect your AI assistant to OptiSigns and show what you can ask it to do.

- [What You'll Need](#WhatYoullNeed)
- [Add OptiSigns to Your AI Assistant](#AddOptiSignsToYourAIAssistant)
- [Sign In and Allow Access](#SignInAndAllowAccess)
- [Upload Files](#UploadFiles)
- [What You Can Ask](#WhatYouCanAsk)
- [Troubleshooting](#Troubleshooting)

With the OptiSigns AI Connector, you can update your screens by asking the AI assistant you already use. Tell ChatGPT, Claude or Grok what you want, and it uploads files, builds playlists, sets schedules, pairs screens and pushes content to them for you.

|  |
| --- |
| **IMPORTANT** |
| The assistant asks you to confirm before it unpairs a screen, replaces what a screen is playing, or cancels scheduled content. Other changes, such as deleting files, editing playlists and schedules, and pairing screens, happen without a prompt unless your AI assistant asks on its own. Deleted files, playlists, schedules and folders go to Trash in the portal, where you can restore them for 30 days. |

---

## What You'll Need

- An OptiSigns account on any plan. The AI Connector is included at no extra cost and is on for every account, so there is nothing to turn on.
- One of these AI assistants:
  - **ChatGPT**
  - **Claude**, on claude.ai, the Claude desktop app or the mobile app
  - **Grok**
  - The coding agents **Claude Code**, **Codex** or **OpenCode**
- On ChatGPT Business and Enterprise, or Claude Team and Enterprise, an admin may need to add OptiSigns for you.
- A web browser for the one-time sign-in.

---

## Add OptiSigns to Your AI Assistant

OptiSigns is listed in the ChatGPT and Claude app directories, so you can add it from there. If your assistant doesn't show the listing, add it as a custom connector with this Server URL, using OAuth as the authentication:

`https://optisigns-mcp.optisigns.com/mcp`

### Claude

Open the [OptiSigns listing in Claude's directory](https://claude.ai/directory/optisigns) and add it. If you aren't signed in to Claude yet, select **Sign in to add** first. This also sets up the Claude desktop and mobile apps.

![Claude directory listing for OptiSigns with the Sign in to add button highlighted](https://support.optisigns.com/hc/article_attachments/58385136770707)

To add it as a custom connector instead, go to **Settings** > **Connectors** > **Add** > **Add custom connector**. Enter **OptiSigns** and the Server URL, select **Add**, then select **Connect**. On Team and Enterprise plans, an organization owner adds the connector.

### ChatGPT

In ChatGPT, open **Plugins**, search for **OptiSigns** and add the OptiSigns app.

To add it as a custom MCP server instead, select **Plugins** > **Add** > **Add custom MCP server**. Enter **OptiSigns** as the name and the Server URL, choose **OAuth**, check **I understand and want to continue**, and add the server. On Business and Enterprise plans, a workspace admin may need to allow custom MCP servers first.

### Grok

On [grok.com](https://grok.com), select **Plugins**, then on the **Connectors** tab select **New Connector** > **Custom**. Enter **OptiSigns** and the Server URL, then select **Add Connector**.

|  |
| --- |
| **TIP** |
| AI assistants change their menus often. If a label doesn't match, look in the assistant's settings for Plugins, Connectors or Apps. |

### Coding Agents

**Claude Code:** install the OptiSigns plugin, then sign in the first time Claude connects, or type `/mcp` and select **optisigns**.

```auto
/plugin marketplace add optisigns/optisigns-claude-plugin
/plugin install optisigns@optisigns
```

**Codex:** run these commands. The second one opens your browser to sign in.

```auto
codex mcp add optisigns --url https://optisigns-mcp.optisigns.com/mcp
codex mcp login optisigns
```

**OpenCode:** add this to the `mcp` section of `opencode.json`, then run `opencode mcp auth optisigns`:

```auto
"optisigns": {
  "type": "remote",
  "url": "https://optisigns-mcp.optisigns.com/mcp",
  "enabled": true
}
```

---

## Sign In and Allow Access

When you connect, your assistant opens the OptiSigns sign-in page. Log in with your OptiSigns email and password, or with Google or Microsoft.

![OptiSigns sign-in page with Sign in with Google, Sign in with Microsoft and an email field](https://support.optisigns.com/hc/article_attachments/58385136771347)

OptiSigns then lists what the assistant is asking to do in your account. Review it and select **Allow**. The assistant never sees your password, and it can only do what you allow and what your OptiSigns role permits.

![Authorize ChatGPT page listing the permissions ChatGPT is requesting, with the Allow button highlighted](https://support.optisigns.com/hc/article_attachments/58385109832979)

To check that it works, start a new chat and ask: "Which playlists are in my account?"

One connection covers every team you belong to, and it can't be limited to one team. If you don't name a team, the assistant works in your default team and tells you which one it used.

|  |
| --- |
| **NOTE** |
| Before you sign in, some assistants can already answer OptiSigns how-to questions from the Help Center. Sign in when you want the assistant to work in your account. |

---

## Upload Files

Each assistant has its own way to send a file to OptiSigns:

- **ChatGPT** - Drag the file into the chat. No other setup is needed.
- **Claude** - Go to **Settings** > **Capabilities** and add `transforge-api.optisigns.com` to the allowed domains for code execution, then attach the file to your chat.
- **Any assistant** - Paste a public link to the file, such as an image, video or PDF, and ask the assistant to upload it.

---

## What You Can Ask

Talk to your assistant like you would brief a coworker, and use the names from your account. For example:

- "Upload this flyer and put it on the break room screen."
- "Create a playlist called Weekly Specials from these four images, 10 seconds each."
- "Play the Breakfast playlist every day from 6 to 11 and the Lunch playlist from 11 to 3."
- "We're closed on Thanksgiving. Skip the lunch menu that day only."
- "Why is the Lobby screen not playing?"
- "Pair a new screen with code ABC123 and name it Front Desk."
- "Set up our brand kit with these colors."
- "Move all the holiday images into a new folder called Holidays 2026."
- "Which screens show the Fall Campaign playlist? Duplicate it as Winter Campaign and put it on those same screens."
- "Add a Dallas weather app to the Lobby playlist."

The assistant can pair and unpair screens, rename them and change their orientation. To find out why a screen isn't playing, it checks whether the screen is online and when it was last seen, what is assigned to it, its storage and its operating hours. It can also create and edit your brand kit, create folders, move items, and rename files, playlists, schedules and screens.

It can add apps such as Weather, World Clock, Website, YouTube and Vimeo, and any other app from your account's app catalog that has a setup form. Schedules follow each screen's local time.

Use the portal for everything else, such as the Designer and Templates, file start and expiration dates, restoring items from Trash, other device settings and remote commands, and users, teams and billing.

To disconnect an assistant, remove OptiSigns from its settings.

---

## Troubleshooting

Here are a few common issues our customers can encounter, and their solutions.

#### "Connection Failed" When Adding the Connector

Check that the Server URL is exactly `https://optisigns-mcp.optisigns.com/mcp`, with no extra spaces.

#### The Sign-In Page Doesn't Open

Allow pop-ups for your assistant's website, then select **Connect** again.

#### "The AI Connector Is Turned Off for This OptiSigns Account"

The AI Connector is on by default, but the account owner or a super admin can turn it off. Ask them to check **Enable AI connector (MCP)** under **Settings** > **Preferences** > **General**. An assistant that is already connected can take up to 15 minutes to see the change.

#### ChatGPT Doesn't Show New Features or Approval Cards

In ChatGPT, go to **Settings** > **Plugins**, select OptiSigns and select **Refresh tools**.

#### The Assistant Can't Do Something You Allowed Later

Permissions are fixed when you sign in. To change them, remove OptiSigns from your assistant, add it again and sign in again.

#### You're Asked to Sign In Again

A connection lasts 30 days from when you first signed in. After that, sign in again to keep using it.

#### Claude Won't Upload a File

Add `transforge-api.optisigns.com` to Claude's allowed domains, as described in [Upload Files](#UploadFiles), or paste a public link to the file instead.

#### Errors After Signing In, or the Assistant Can't Find Something

Use the exact names shown in the portal. If errors continue, remove the connector from your assistant, add it again and sign in again.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the AI Connector.

---

## Related Articles

- [AI Tools in OptiSigns: OptiBot, AI Designer, OptiDev and the AI Connector](https://support.optisigns.com/hc/en-us/articles/57688527779219?ref=related)
- [Build Integrations Using the OptiSigns Enterprise App](https://support.optisigns.com/hc/en-us/articles/13320135306515?ref=related)
- [How to Integrate API and Publish API Data via OptiSync](https://support.optisigns.com/hc/en-us/articles/22875592994195?ref=related)
- [OptiDev Add-on - Free Trial and Pricing](https://support.optisigns.com/hc/en-us/articles/54095075680275?ref=related)
