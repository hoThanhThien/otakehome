---
title: "How to Use the CountUp App"
slug: "how-to-use-the-countup-app-360041222994"
article_id: "360041222994"
source_url: "https://support.optisigns.com/hc/en-us/articles/360041222994-How-to-Use-the-CountUp-App"
updated_at: "2026-12-15T17:44:20Z"
---

# How to Use the CountUp App

Article URL: https://support.optisigns.com/hc/en-us/articles/360041222994-How-to-Use-the-CountUp-App

Last updated: 2026-12-15T17:44:20Z

### In this article, we'll show how to display a count up timer on your digital signs with OptiSigns.

- [What You'll Need](#WhatYoullNeed)
- [Creating a CountUp App](#CreatingACountUpApp)
- [Theme, Display and Advanced Settings](#ThemeSettings)
- [Deploying a CountUp App](#DeployingACountUpApp)
- [Troubleshooting](#Troubleshooting)

The CountUp app shows a timer that counts up from a date and time you pick. Show how long it's been since your grand opening, your last safety incident or a project kickoff, and let your screens keep the count running.

![CountUp app on a screen, a blue Ring timer showing days, hours, minutes and seconds](https://support.optisigns.com/hc/article_attachments/58340638819347)

---

## What You'll Need

- An OptiSigns account - [**Standard Plan** or higher](https://www.optisigns.com/pricing)
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653)
- A screen, set up and paired with OptiSigns ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))

---

## Creating a CountUp App

From the OptiSigns portal, go to **Files/Assets** and click **Apps**.

![OptiSigns Files/Assets page with the Apps button highlighted](https://support.optisigns.com/hc/article_attachments/58340638825363)

Search for **CountUp** and click the **CountUp** app.

![Add App dialog searched for CountUp, with the CountUp app card highlighted](https://support.optisigns.com/hc/article_attachments/58340638826131)

The **CountUp** settings open. Every change shows up right away in the preview on the right, and the menu above the preview switches it between screen orientations. Fill in the basic settings:

- **Name** - The name of your CountUp asset in OptiSigns. It doesn't show on your screens.
- **Text** - The title above the timer, such as **Days Since Our Grand Opening**. Up to 100 characters.
- **Start Time** - The date and time the timer counts up from.
- **Timer Style** - How the timer looks: **Flip**, **Basic**, **Ring** or **Slide**.
- **Theme** - A preset color scheme: **Sky**, **Grape**, **Carrot**, **Pineapple**, **Flamingo**, **Urban**, **Watermelon**, **Neapolitan**, **Meadow**, **Forest**, **Light** or **Dark**. Choose **Custom** to pick your own colors in **Theme Settings**.

![CountUp settings with Name, Text, Start Time, Timer Style and Theme filled in](https://support.optisigns.com/hc/article_attachments/58340632927379)

Click the calendar icon in **Start Time** and pick a date, or type it as MM/DD/YYYY. Then click the time box and pick a time from the list.

![Start Time calendar open with January 1 highlighted](https://support.optisigns.com/hc/article_attachments/58340638837267)

### Theme Settings

Click **Theme Settings** to fine-tune the look. It opens by itself when **Theme** is set to **Custom**.

- **Primary Color** - The background color. Enter a hex code or click the swatch to use the color picker.
- **Secondary Color** - The text color.
- **Font Size** - Keep **Default**, or choose **Custom** and enter a size from 1 to 50.
- **Transparency** - Drag the slider to make the background color more transparent, from 0% to 100%.
- **Background Image** - Keep **Default**, or choose **Custom**, then click **Choose** next to **Image** to pick a picture from your Files/Assets. PNG, JPEG, GIF, BMP and SVG are supported.

|  |
| --- |
| **NOTE** |
| Changing a color, the font size or the transparency switches **Theme** to **Custom**. |

![Theme Settings open with Background Image set to Custom and the Choose button highlighted](https://support.optisigns.com/hc/article_attachments/58340632930067)

|  |
| --- |
| **TIP** |
| For full transparency when you use the app in a Designer layout or a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573), set **Background Image** to **Transparent** in **Edit Screen** for your device. |

### Display Settings

Click **Display Settings** to choose what the timer shows:

- **Show** - Which units the timer shows.
- **Days to seconds** - Days, hours, minutes and seconds.
- **Days only** - Just the number of days.
- **Custom** - Any mix you pick in **Show these**: **Days**, **Hours**, **Minutes** and **Seconds**. Pick at least one.
- **Show Date** - Turn this on to show the start date on the timer, then pick a **Date Format**.
- **Language** - The language of the timer labels and the date: **English**, **Deutsch (German)**, **Español (Spanish)**, **Français (French)**, **Português (Portuguese)**, **Svenska (Swedish)**, **Italiano (Italian)**, **Nederlands (Dutch)** or **中文 (Simplified Chinese)**.

![Display Settings with Show set to Custom, the four units picked, and Show Date turned on](https://support.optisigns.com/hc/article_attachments/58340638840467)

### Advanced

Click **Advanced** for the time zone and repeat options:

- **Time Zone** - Which clock the timer follows.
- **Device's timezone** - Each screen counts from the Start Time on its own clock, so screens in different time zones show different counts.
- **Custom** - Pick one time zone in **Custom timezone**, so every screen shows the same count.
- **Recurring** - Turn this on to restart the count on a schedule. Set **Repeat Every** to a number of days, weeks, months or years (for weeks, pick the days in **On**), then choose when it **Ends**:
- **Never** - The count keeps restarting.
- **On** - It stops repeating on a date you choose, which must be after the Start Time.
- **After** - It stops after the number of occurrences you enter.

![Advanced section with Time Zone set to Custom, a custom time zone chosen and Recurring turned on](https://support.optisigns.com/hc/article_attachments/58340632935699)

Click **Save**. Your CountUp app is now in your **Files/Assets**.

|  |
| --- |
| **NOTE** |
| When **Save** is greyed out, something is missing. Hover over **Save** to see what, or look for the red message under a field: no units picked in **Show these**, no time zone in **Custom timezone**, or no picture for a custom **Background Image**. |

![New CountUp asset shown in Files/Assets](https://support.optisigns.com/hc/article_attachments/58340632939027)

CountUp assets you made before this version keep playing as they are. Open one and it shows your saved settings in this form, so there's nothing to redo.

---

## Deploying a CountUp App

To push your CountUp app to a screen, go to **Screens**, then click **Edit** next to the screen you want to use.

![Screens list with the Edit button highlighted on a screen row](https://support.optisigns.com/hc/article_attachments/58340638844179)

The **Edit Screen** window opens. Set **Content Type** to **Asset**, then click **Change** next to **Selected Asset**.

![Edit Screen window with Content Type set to Asset and the Change button highlighted](https://support.optisigns.com/hc/article_attachments/58340638844947)

The **Select Asset** window opens. Search for your CountUp app, click it, then click **Select**.

![Select Asset window with the CountUp asset selected](https://support.optisigns.com/hc/article_attachments/58340632943891)

Back in **Edit Screen**, click **Save**. Your count up timer now plays on your screen.

You can also add your CountUp app to a Playlist or Schedule, or show it in one zone of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573).

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the CountUp app, and how to solve them.

#### Save Is Greyed Out

Hover over **Save** to see what's missing. The usual causes are **Show** set to **Custom** with no units picked, **Time Zone** set to **Custom** with no time zone chosen, or **Background Image** set to **Custom** with no picture chosen.

#### Screens Show Different Counts

With **Time Zone** set to **Device's timezone**, each screen uses its own clock. To make every screen show the same count, open **Advanced**, set **Time Zone** to **Custom** and choose one time zone.

#### "The End Date Must Be After the Start Time Date"

A recurring count can't stop repeating before its Start Time. In **Advanced**, pick an **Ends On** date after the **Start Time**.

#### The Screen Shows "Something Went Wrong"

The screen couldn't load the timer. The message shows an error code and a reference number. Send both to our support team so we can look it up.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the CountUp app.

---

## Related Articles

- [How to Use the CountDown App](https://support.optisigns.com/hc/en-us/articles/360041638433?ref=related)
- [How to Use the Facebook Counter App](https://support.optisigns.com/hc/en-us/articles/360044619014?ref=related)
- [How to use Instagram Counter App](https://support.optisigns.com/hc/en-us/articles/360047501233?ref=related)
- [How to Use the Simple Clock App](https://support.optisigns.com/hc/en-us/articles/360042950593?ref=related)
- [How to Create and Use the Split Screen App](https://support.optisigns.com/hc/en-us/articles/360026559573?ref=related)
