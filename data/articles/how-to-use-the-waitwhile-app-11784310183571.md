---
title: "How to Use the Waitwhile App"
slug: "how-to-use-the-waitwhile-app-11784310183571"
article_id: "11784310183571"
source_url: "https://support.optisigns.com/hc/en-us/articles/11784310183571-How-to-Use-the-Waitwhile-App"
updated_at: "2026-12-16T16:51:43Z"
---

# How to Use the Waitwhile App

Article URL: https://support.optisigns.com/hc/en-us/articles/11784310183571-How-to-Use-the-Waitwhile-App

Last updated: 2026-12-16T16:51:43Z

### In this article, we'll show how to display your Waitwhile waitlist on your digital signs with OptiSigns.

- [What You'll Need](#WhatYoullNeed)
- [Get Your Waitlist Links From Waitwhile](#GetYourWaitlistLinksFromWaitwhile)
- [Creating a Waitwhile App](#CreatingAWaitwhileApp)
- [Deploying a Waitwhile App](#DeployingAWaitwhileApp)
- [Troubleshooting](#Troubleshooting)

[Waitwhile](https://waitwhile.com/) lets your customers join your waitlist by scanning a QR code or from a link you text them, even before they arrive. With the Waitwhile app, your screens show that waitlist live, with an optional QR code so people in the room can join it right from the screen.

---

## What You'll Need

- An OptiSigns account - [**Standard Plan** or higher](https://www.optisigns.com/pricing)
- A [Waitwhile](https://waitwhile.com/) account with a waitlist
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653)
- A screen, set up and paired with OptiSigns ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))

---

## Get Your Waitlist Links From Waitwhile

The app uses two links from your Waitwhile account: the link where your waitlist can be viewed, and the link people use to join it.

Sign in to your [Waitwhile](https://waitwhile.com/) account, click **Settings**, then click **Waitlist**. Under **Public links**, copy the link under **Your waitlist can be viewed online at**. This is your **Waitlist URL**.

![Waitwhile Waitlist settings with the link under Your waitlist can be viewed online at highlighted](https://support.optisigns.com/hc/article_attachments/58510673100179)

If you want a QR code on your screens, also copy the link under **People can join your waitlist online at**. This is your **Join Waitlist URL**.

![Waitwhile Waitlist settings with the link under People can join your waitlist online at highlighted](https://support.optisigns.com/hc/article_attachments/58510673101331)

---

## Creating a Waitwhile App

From the OptiSigns portal, go to **Files/Assets** and click **Apps**.

![OptiSigns Files/Assets page with the Apps button highlighted](https://support.optisigns.com/hc/article_attachments/58510681368083)

Search for **Waitwhile** and click the **Waitwhile** app.

![Add App dialog searched for Waitwhile, with the Waitwhile app card highlighted](https://support.optisigns.com/hc/article_attachments/58510681368979)

The **Waitwhile** settings open. Fill in the basic settings:

- **Name** - The name of your Waitwhile asset in OptiSigns. It doesn't show on your screens.
- **Waitlist URL** - The link you copied from **Your waitlist can be viewed online at** in Waitwhile.
- **Update Interval** - How often, in seconds, the app checks your waitlist for changes. The default is 600 seconds (10 minutes).

![Waitwhile app settings with Name filled in and the Waitlist URL field highlighted](https://support.optisigns.com/hc/article_attachments/58510681370003)

Check **Auto Scroll** if your waitlist is longer than your screen, so the whole list scrolls into view:

- **Scroll Type** - How the page moves.
- **Down & Up** - Scrolls down the page, then back up.
- **Scroll To** - Moves to a set point on the page. Enter that point in pixels in **Scroll To**. It can't be more than **Page Height**.
- **Speed** - How fast the page scrolls: **Slow**, **Medium** or **Fast**. Choose **Custom** to set the speed on a slider from 1 to 20. Slower is easier for viewers to read.
- **Page Height** - The height of your waitlist page in pixels. The app needs this because it can't tell how long your waitlist is. The default is 3000.

![Auto Scroll checked, showing Scroll Type, Speed and Page Height](https://support.optisigns.com/hc/article_attachments/58510673105299)

Then set how the waitlist fits on your screen and whether to show a QR code:

- **Zoom** - Makes the waitlist bigger or smaller on your screens, from 20% to 500%. Click **+** or **-** to change it by 10%.
- **Show QR Code** - Checked by default. Shows a QR code that people can scan to join your waitlist. Uncheck it to hide the QR code.
- **Join Waitlist URL** - The link you copied from **People can join your waitlist online at** in Waitwhile.
- **QR Code Position** - Which corner the QR code sits in: **Top Left**, **Top Right**, **Bottom Left** or **Bottom Right** (the default).
- **QR Code Size** - Keep **Auto**, or choose **Custom** and enter a size in pixels, 10 or more.

Click **Save**. Your Waitwhile app is now in your **Files/Assets**.

![Show QR Code checked with a Join Waitlist URL entered and the Save button highlighted](https://support.optisigns.com/hc/article_attachments/58510673107731)

To change it later, click the app in **Files/Assets**.

---

## Deploying a Waitwhile App

To show your waitlist on a screen, go to **Screens**, click **Edit** next to the screen you want to use, set **Content Type** to **Asset**, and pick your Waitwhile app. For the full steps, see [Assign Content to Your Screens](https://support.optisigns.com/hc/en-us/articles/360016375153).

You can also add your Waitwhile app to a Playlist or Schedule, or show it in one zone of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573).

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the Waitwhile app, and how to solve them.

#### "This Website Prevents Itself From Being Displayed in an iFrame"

When you click **Save**, the app checks that your **Waitlist URL** can be shown inside another page. This message means that page blocks it. Make sure you copied the link under **Your waitlist can be viewed online at** in Waitwhile, not another page of your Waitwhile account.

#### The App Won't Save and Names a Field

A required field is empty or out of range. Check **Waitlist URL**, and, when they're turned on, **Page Height** and **Scroll To** under **Auto Scroll**, **Join Waitlist URL** under **Show QR Code**, and the size when **QR Code Size** is **Custom**.

#### Part of the Waitlist Never Shows

Check **Auto Scroll**, then raise **Page Height** until the scroll reaches the bottom of your list. You can also lower **Zoom** to fit more of the list on your screen.

#### The Screen Doesn't Show the Latest Changes

The app checks your waitlist every **Update Interval** seconds. Lower the number to see changes sooner.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the Waitwhile app.

---

## Related Articles

- [Assign content to your screens](https://support.optisigns.com/hc/en-us/articles/360016375153?ref=related)
- [How to Use the Website App and Display URLs on OptiSigns](https://support.optisigns.com/hc/en-us/articles/360016382473?ref=related)
- [How to use Scrolling Website App](https://support.optisigns.com/hc/en-us/articles/360056356414?ref=related)
- [How to use Kiosk Lite (formerly known as Interactive Kiosk app)](https://support.optisigns.com/hc/en-us/articles/360053993934?ref=related)
- [How to Create and Use the Split Screen App](https://support.optisigns.com/hc/en-us/articles/360026559573?ref=related)
