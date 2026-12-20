---
title: "How to Use the Web Scripting App"
slug: "how-to-use-the-web-scripting-app-1500012522362"
article_id: "1500012522362"
source_url: "https://support.optisigns.com/hc/en-us/articles/1500012522362-How-to-Use-the-Web-Scripting-App"
updated_at: "2026-12-09T16:45:04Z"
---

# How to Use the Web Scripting App

Article URL: https://support.optisigns.com/hc/en-us/articles/1500012522362-How-to-Use-the-Web-Scripting-App

Last updated: 2026-12-09T16:45:04Z

### In this article, we'll show you how to record a login script and use it to show sign-in protected web pages on your screens.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Record Your Script](#RecordYourScript)
- [Create a Web Scripting Asset](#CreateAWebScriptingAsset)
- [Show It on Your Screens](#ShowItOnYourScreens)
- [How Your Script Is Protected](#HowYourScriptIsProtected)
- [Troubleshooting and Frequently Asked Questions](#Troubleshooting)

The Web Scripting app signs in to a website for your screens and opens the page you want to show, with no coding.

---

## What You'll Need

- An OptiSigns account on the [**Pro Plus Plan** or higher](https://www.optisigns.com/pricing).
- The Chrome browser on your computer, to record your script with the Burp Suite recorder extension.
- The username and password for the website you want to show. If the site uses two-factor authentication (2FA), you'll also need access to its authenticator setup.

|  |
| --- |
| **NOTE** |
| Web Scripting is not supported on Samsung smart TVs, LG webOS smart TVs, Apple TV devices, ChromeOS devices running the OptiSigns web app, or Fire TV devices running Vega OS. |

---

## How It Works

You record yourself signing in to the website once, using a free browser extension. The recording is your script. You paste it into a Web Scripting asset in OptiSigns, and your screens replay it to sign in and open the right page every time the asset plays.

OptiSigns encrypts the script, including any username and password in it, as soon as it leaves your browser. It is decrypted only on the screen, right before the fields are filled in. For an extra layer of protection, you can also lock it with your own Master Password.

---

## Record Your Script

We use the Burp Suite recorder extension from PortSwigger in this article. Other tools work too, as long as they produce a similar script.

### Install the Recorder

Open Chrome and go to the [Chrome Web Store](https://chromewebstore.google.com/). Search for PortSwigger's Burp Suite recorder extension, now listed as **Login Recorder for Burp Suite**, and click it in the results.

![Chrome Web Store search results showing the Burp Suite Navigation Recorder extension](https://support.optisigns.com/hc/article_attachments/1500019933121)

Click **Add to Chrome**.

![Burp Suite Navigation Recorder page in the Chrome Web Store with the Add to Chrome button](https://support.optisigns.com/hc/article_attachments/1500019933141)

Chrome confirms that the extension has been added, and its icon appears in the toolbar.

![Chrome message confirming Burp Suite Navigation Recorder has been added, with its icon in the toolbar](https://support.optisigns.com/hc/article_attachments/1500019660122)

Click the recorder icon in the toolbar, then click **Open settings** to finish the setup.

![Recorder pop-up asking to finish setup, with the Open settings button](https://support.optisigns.com/hc/article_attachments/1500019660142)

Scroll down and turn on **Allow in Incognito**, then close the settings tab.

![Chrome extension settings for the recorder with the Allow in Incognito toggle turned on](https://support.optisigns.com/hc/article_attachments/1500019660162)

### Record Your Sign-In

Click the recorder icon again and click **Start recording**. An Incognito window opens.

![Burp Suite Navigation Recorder pop-up with the Start recording button](https://support.optisigns.com/hc/article_attachments/1500019933161)

In the Incognito window, enter the URL of the page you want to show on your screens. Fill in the sign-in form, for example your username and password, and click the sign-in button.

|  |
| --- |
| **IMPORTANT** |
| A few habits prevent most problems later. Always start with the URL of the page you want to display, and let the website redirect you to its sign-in page. Click the **Login** button instead of pressing Enter. Type slowly and get every field right the first time, without Backspace or the arrow keys. If you make a mistake, start the recording again. |

![Website sign-in page in an Incognito window while the recorder captures the username, password and Login click](https://support.optisigns.com/hc/article_attachments/1500019660182)

After you sign in, you can click around, open a specific page or scroll to the part you want to show. When you're done, click the recorder icon and click **Stop recording**. The Incognito window closes.

![Recorder pop-up over the signed-in dashboard with the Stop recording button](https://support.optisigns.com/hc/article_attachments/1500019933181)

Back in your normal Chrome window, click the recorder icon and click **Copy to clipboard**. Your script is now ready to paste into OptiSigns.

![Recorder pop-up showing Recording complete with the Copy to clipboard button](https://support.optisigns.com/hc/article_attachments/1500019660322)

### If Your Sign-In Uses 2FA

If the website asks for a code from an authenticator app, you'll need the 2FA **Secret Key** as well as the script.

While you set up the authenticator for the account, click the option to enter a key instead of scanning the QR code. On this example site it is **I Can't Scan the QR Code**.

![Authenticator setup page with a QR code and the I Can't Scan the QR Code link](https://support.optisigns.com/hc/article_attachments/58224065863059)

The site shows the Secret Key. Copy it and keep it for later, then finish the 2FA setup.

![Authenticator setup page showing the Secret Key to enter manually](https://support.optisigns.com/hc/article_attachments/58224065863827)

Then record your script as described in [Record Your Sign-In](#RecordYourSignIn). When you finish, you should have the recorded script, the 2FA Secret Key and a 2FA code from your authenticator.

---

## Create a Web Scripting Asset

Sign in to [OptiSigns](https://app.optisigns.com/). Click **Files/Assets**, then click **Apps**.

![Files/Assets page with the Apps button highlighted](https://support.optisigns.com/hc/article_attachments/58224081339795)

Search for **Web Scripting** and click the **Web Scripting** app.

![Add App window searched for Web Scripting, with the Web Scripting app highlighted](https://support.optisigns.com/hc/article_attachments/58224081341331)

Fill in the Web Scripting form.

![Web Scripting form with Name, Master Password, Recorded Script, 2FA and delay fields](https://support.optisigns.com/hc/article_attachments/58224065868435)

- **Name** - The name of the asset in your Files/Assets list. It is not shown on your screens.
- **Master Password** - Optional. Tick the box to lock the script with a password of your own, on top of OptiSigns' encryption. A password field appears next to the box. If you use one, you'll need to enter it once on each screen, and when you open the asset to edit it.
- **Recorded Script** - Paste the script you copied from the recorder. The script is easy to read, so you can make small changes to it if you need to.
- **Scripts Injection** - Optional. JavaScript of your own to run on the page. This field only appears on accounts where script injection is turned on.
- **Block third-party cookies** - Turn this on to block third-party cookies on the website.
- **Secret 2FA** - The Secret Key from the 2FA setup. Only needed if your sign-in uses 2FA.
- **Recorded 2FA Code** - The 2FA code you used while recording. Together with the Secret Key, it lets the asset keep signing in with 2FA.
- **Delay Execute 2FA JavaScript** - How many seconds to wait before entering the 2FA code. The default is 5, and the minimum is 1.
- **Delay Execute JavaScript** - How many seconds to wait before running the script on the page. The default is 10, and the minimum is 1.

![Web Scripting form with the Master Password box ticked and the Enter master password field next to it](https://support.optisigns.com/hc/article_attachments/58224065868947)

Click **Save**. Save stays unavailable until both **Name** and **Recorded Script** are filled in.

---

## Show It on Your Screens

Once it's saved, your Web Scripting asset works like any other asset. Assign it directly to a screen, or add it to a playlist, a schedule or a Split Screen zone.

If you didn't set a Master Password, there's nothing else to do. Your screens decrypt the script with OptiSigns' private key and run it.

If you set a Master Password, enter it once on each screen that plays the asset. One entry is enough for every Web Scripting asset that uses the same Master Password.

---

## How Your Script Is Protected

When anyone other than the person who created a Web Scripting asset opens it, the sensitive fields are hidden and the form shows **Sensitive fields are hidden. Use Override to replace.** They can't read the script. To change **Recorded Script** or **Scripts Injection**, they have to click **Override** and paste a new one.

![Web Scripting form opened by another user, with the script fields hidden and Override buttons](https://support.optisigns.com/hc/article_attachments/51710297912979)

If the asset uses a Master Password, its creator also has to enter the Master Password before the script is shown.

Your script is encrypted in your browser, travels over HTTPS to OptiSigns' servers and is stored there encrypted. It is then sent securely to your screens and decrypted on the screen right before it runs on the website.

![Diagram of the script encrypted in the browser, stored encrypted on OptiSigns servers and decrypted on the player](https://support.optisigns.com/hc/article_attachments/1500019937601)

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the Web Scripting app, and how to solve them.

#### The Screen Shows the Sign-In Page Instead of My Page

Record the script again. Start the recording from the URL of the page you want to show, click the **Login** button instead of pressing Enter, and type every field correctly the first time. If the site takes a while to load, raise **Delay Execute JavaScript**.

#### The 2FA Code Is Not Accepted

Check that **Secret 2FA** holds the Secret Key from the site's authenticator setup, not a one-time code, and that **Recorded 2FA Code** holds the code you used while recording. If the 2FA page loads slowly, raise **Delay Execute 2FA JavaScript**.

#### I Can't Click Save

**Name** and **Recorded Script** are required. If you ticked **Master Password**, enter a password too.

#### I Don't See the Scripts Injection Field

Scripts Injection only appears on accounts where it is turned on. Contact our support team if you need it.

#### I Don't See the Web Scripting App

Web Scripting is available on the Pro Plus Plan or higher. Check your plan, or contact our support team.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the Web Scripting app.

---

## Related Articles

- [How to use Secured Dashboard App](https://support.optisigns.com/hc/en-us/articles/19589190970771)
- [How to Display Content From Websites That Require a Login](https://support.optisigns.com/hc/en-us/articles/360037391854)
- [How to Use the Advanced Website App](https://support.optisigns.com/hc/en-us/articles/5149077938835)
- [How to Use the Website Screenshot app](https://support.optisigns.com/hc/en-us/articles/10259143299219)
- [How to Use the Website App and Display URLs on OptiSigns](https://support.optisigns.com/hc/en-us/articles/360016382473)
