---
title: "How to Use the CountDown App"
slug: "how-to-use-the-countdown-app-360041638433"
article_id: "360041638433"
source_url: "https://support.optisigns.com/hc/en-us/articles/360041638433-How-to-Use-the-CountDown-App"
updated_at: "2026-12-15T17:44:30Z"
---

# How to Use the CountDown App

Article URL: https://support.optisigns.com/hc/en-us/articles/360041638433-How-to-Use-the-CountDown-App

Last updated: 2026-12-15T17:44:30Z

### In this article, we'll show how to display a countdown timer on your digital signs with OptiSigns.

- [What You'll Need](#WhatYoullNeed)
- [Creating a CountDown App](#CreatingACountDownApp)
- [Theme, Display and Advanced Settings](#ThemeSettings)
- [Deploying a CountDown App](#DeployingACountDownApp)
- [Troubleshooting](#Troubleshooting)

The CountDown app shows a timer that counts down to a date and time you pick, then shows your message when it reaches zero. Count down to a product launch, a holiday sale or the start of an event, and let your screens build the anticipation.

![CountDown app on a screen, a blue Flip timer showing days, hours, minutes and seconds](https://support.optisigns.com/hc/article_attachments/58340364433299)

---

## What You'll Need

- An OptiSigns account - [**Standard Plan** or higher](https://www.optisigns.com/pricing)
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653)
- A screen, set up and paired with OptiSigns ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))

---

## Creating a CountDown App

From the OptiSigns portal, go to **Files/Assets** and click **Apps**.

![OptiSigns Files/Assets page with the Apps button highlighted](https://support.optisigns.com/hc/article_attachments/58340326442643)

Search for **CountDown** and click the **CountDown** app.

![Add App dialog searched for CountDown, with the CountDown app card highlighted](https://support.optisigns.com/hc/article_attachments/58340364434451)

The **CountDown** settings open. Every change shows up right away in the preview on the right, and the menu above the preview switches it between screen orientations. Fill in the basic settings:

- **Name** - The name of your CountDown asset in OptiSigns. It doesn't show on your screens.
- **Text** - The title above the timer, such as **Countdown to Our Grand Opening**. Up to 100 characters.
- **End Time** - The date and time the timer counts down to.
- **Message** - What your screens show when the timer reaches zero, such as **We're Open!** Up to 100 characters.
- **Timer Style** - How the timer looks: **Flip**, **Basic**, **Ring** or **Slide**.
- **Theme** - A preset color scheme: **Sky**, **Grape**, **Carrot**, **Pineapple**, **Flamingo**, **Urban**, **Watermelon**, **Neapolitan**, **Meadow**, **Forest**, **Light** or **Dark**. Choose **Custom** to pick your own colors in **Theme Settings**.

![CountDown settings with Name, Text, End Time, Message, Timer Style and Theme filled in](https://support.optisigns.com/hc/article_attachments/58340326443667)

Click the calendar icon in **End Time** and pick a date, or type it as MM/DD/YYYY. Then click the time box and pick a time from the list.

![End Time calendar open with December 31 highlighted](https://support.optisigns.com/hc/article_attachments/58340326444307)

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

![Theme Settings open with Background Image set to Custom and the Choose button highlighted](https://support.optisigns.com/hc/article_attachments/58340326445075)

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
- **Show Date** - Turn this on to show the end date on the timer, then pick a **Date Format**.
- **Language** - The language of the timer labels and the date: **English**, **Deutsch (German)**, **Español (Spanish)**, **Français (French)**, **Português (Portuguese)**, **Svenska (Swedish)**, **Italiano (Italian)**, **Nederlands (Dutch)** or **中文 (Simplified Chinese)**.

![Display Settings with Show set to Custom, the four units picked, and Show Date turned on](https://support.optisigns.com/hc/article_attachments/58340326445587)

### Advanced

Click **Advanced** for the time zone and repeat options:

- **Time Zone** - Which clock the timer follows.
- **Device's timezone** - Each screen counts down to the End Time on its own clock, so screens in different time zones reach zero at different moments.
- **Custom** - Pick one time zone in **Custom timezone**, so every screen reaches zero at the same moment.
- **Recurring** - Turn this on to start the countdown again on a schedule. Set **Repeat Every** to a number of days, weeks, months or years (for weeks, pick the days in **On**), then choose when it **Ends**:
- **Never** - The countdown keeps repeating.
- **On** - It stops repeating on a date you choose, which must be after the End Time.
- **After** - It stops after the number of occurrences you enter.

![Advanced section with Time Zone set to Custom, a custom time zone chosen and Recurring turned on](https://support.optisigns.com/hc/article_attachments/58340326446483)

Click **Save**. Your CountDown app is now in your **Files/Assets**.

|  |
| --- |
| **NOTE** |
| When **Save** is greyed out, something is missing. Hover over **Save** to see what, or look for the red message under a field: no units picked in **Show these**, no time zone in **Custom timezone**, or no picture for a custom **Background Image**. |

![New CountDown asset shown in Files/Assets](https://support.optisigns.com/hc/article_attachments/58340364441235)

CountDown assets you made before this version keep playing as they are. Open one and it shows your saved settings in this form, so there's nothing to redo.

---

## Deploying a CountDown App

To push your CountDown app to a screen, go to **Screens**, then click **Edit** next to the screen you want to use.

![Screens list with the Edit button highlighted on a screen row](https://support.optisigns.com/hc/article_attachments/58340326447763)

The **Edit Screen** window opens. Set **Content Type** to **Asset**, then click **Change** next to **Selected Asset**.

![Edit Screen window with Content Type set to Asset and the Change button highlighted](https://support.optisigns.com/hc/article_attachments/58340364443539)

The **Select Asset** window opens. Search for your CountDown app, click it, then click **Select**.

![Select Asset window with the CountDown asset selected](https://support.optisigns.com/hc/article_attachments/58340364443923)

Back in **Edit Screen**, click **Save**. Your countdown now plays on your screen.

You can also add your CountDown app to a Playlist or Schedule, or show it in one zone of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573).

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the CountDown app, and how to solve them.

#### Save Is Greyed Out

Hover over **Save** to see what's missing. The usual causes are **Show** set to **Custom** with no units picked, **Time Zone** set to **Custom** with no time zone chosen, or **Background Image** set to **Custom** with no picture chosen.

#### Screens Reach Zero at Different Times

With **Time Zone** set to **Device's timezone**, each screen uses its own clock. To make every screen reach zero together, open **Advanced**, set **Time Zone** to **Custom** and choose one time zone.

#### "The End Date Must Be After the End Time Date"

A recurring countdown can't stop repeating before its first End Time. In **Advanced**, pick an **Ends On** date after the **End Time**.

#### The Screen Shows "Something Went Wrong"

The screen couldn't load the timer. The message shows an error code and a reference number. Send both to our support team so we can look it up.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the CountDown app.

---

## Related Articles

- [How to Use the CountUp App](https://support.optisigns.com/hc/en-us/articles/360041222994?ref=related)
- [How to Use the Simple Clock App](https://support.optisigns.com/hc/en-us/articles/360042950593?ref=related)
- [How to create and use Virtual Screen App](https://support.optisigns.com/hc/en-us/articles/360055900513?ref=related)
- [Widgets in Designer](https://support.optisigns.com/hc/en-us/articles/42436941395475?ref=related)
- [How to Create and Use the Split Screen App](https://support.optisigns.com/hc/en-us/articles/360026559573?ref=related)
