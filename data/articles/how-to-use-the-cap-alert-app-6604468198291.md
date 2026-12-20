---
title: "How to Use the CAP Alert App"
slug: "how-to-use-the-cap-alert-app-6604468198291"
article_id: "6604468198291"
source_url: "https://support.optisigns.com/hc/en-us/articles/6604468198291-How-to-Use-the-CAP-Alert-App"
updated_at: "2026-12-15T17:41:34Z"
---

# How to Use the CAP Alert App

Article URL: https://support.optisigns.com/hc/en-us/articles/6604468198291-How-to-Use-the-CAP-Alert-App

Last updated: 2026-12-15T17:41:34Z

### In this article, we'll set up the CAP Alert app, add an alert tone, and test it on your screens.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Create a CAP Alert App](#CreateACAPAlertApp)
  - [Alert Tone](#AlertTone)
- [Test Your CAP Alert](#TestYourCAPAlert)
- [Troubleshooting and Frequently Asked Questions](#Troubleshooting)

Emergency alert systems such as Everbridge, Rave and Alertus can push CAP (Common Alerting Protocol) and IPAWS (Integrated Public Alert and Warning System) messages to digital signage. The CAP Alert app connects those systems to OptiSigns.

When your alert system sends a message to the app's webhook, the alert takes over your target screens and shows the emergency message, with an optional alert tone. When the emergency is over, the screens go back to their usual content.

![Example CAP alert on a screen showing a severe thunderstorm warning](https://support.optisigns.com/hc/article_attachments/6605782051731)

---

## What You'll Need

- An OptiSigns account on the [Pro Plus Plan or higher](https://www.optisigns.com/pricing)
- An emergency alert system or feed that sends CAP/IPAWS messages
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653-What-hardware-and-devices-are-supported)
- A screen, [set up and paired with OptiSigns](https://support.optisigns.com/hc/en-us/articles/18823504383891-OptiSigns-Getting-Started-Guide)

---

## How It Works

The CAP Alert app gives you a webhook URL. Your alert system posts CAP messages to that URL. The app checks each message against your filters, then shows the alert on the screens or screen tags you target for the **Emergency Duration** you set. If the alert tone is on, the screens also play a tone while the alert is showing.

---

## Create a CAP Alert App

In the OptiSigns portal, go to **Files/Assets**, then click **Apps** in the left sidebar.

![Files/Assets page with the Apps button marked in the left sidebar](https://support.optisigns.com/hc/article_attachments/58340305837843)

Search for **CAP**, then click **CAP Alert**.

![Add App dialog searched for CAP, with the CAP Alert card marked](https://support.optisigns.com/hc/article_attachments/58340305838867)

The CAP Alert form opens, with your settings on the left and a preview on the right.

![CAP Alert form with name, content type, webhook, target, status and duration fields](https://support.optisigns.com/hc/article_attachments/58340284609555)

- **Name** - The name of your asset. It is not shown on screens.
- **Content Type** - How the app receives alerts.
- **Post to Webhook** - Your alert system posts CAP messages to the app's webhook. Use this for live alerts.
- **XML** - Paste a CAP message into the app directly.
- **Webhook** - The URL your alert system posts to. It reads **Available after you save** until you click **Save** for the first time, then shows the URL with a copy button.
- **Enable Authentication** - Turn this on to require a **Username** and **Password** on every webhook call.
- **Target** - Choose whether the alert goes to specific **Screens** or to screen tags.
- **Screens** - The screens, or screen tags, the alert takes over.
- **Send test alert** - Sends a test alert to your target screens. It becomes available after you save. See [Test Your CAP Alert](#TestYourCAPAlert).
- **Status** - **Active** or **Inactive**.
- **Emergency Duration (seconds)** - How long an alert takes over the screens. The default is 600 seconds.

Turn on **Enable Authentication** to show the **Username** and **Password** fields:

![Enable Authentication turned on, showing the Username and Password fields](https://support.optisigns.com/hc/article_attachments/58340305841555)

If you choose **XML** as the **Content Type**, paste your CAP message into the **XML** box that appears. If the message isn't valid XML, the form shows **Please enter valid XML data.**

|  |
| --- |
| **NOTE** |
| With **XML**, the form has no **Webhook**, **Send test alert** or **Alert Tone** settings. Use **Post to Webhook** for live alerts with a tone. |

![XML content type with an invalid message and the Please enter valid XML data error](https://support.optisigns.com/hc/article_attachments/58340284613011)

If you set **Status** to **Inactive**, the form shows a warning: the app ignores incoming alerts, and screens will not show them, until you set it back to **Active**.

![Status set to Inactive, with the warning that the app ignores incoming alerts](https://support.optisigns.com/hc/article_attachments/58340284614163)

### Event Filters

Click **Event Filters** to choose which alerts take over your screens. By default, every alert does.

![Event Filters expanded, showing status, severity, certainty, urgency, content and code filters](https://support.optisigns.com/hc/article_attachments/58340284614931)

- **Status** - The CAP message status values to accept, such as Actual. Alerts with any other status are filtered out.
- **Severity**, **Certainty**, **Urgency** - Standard CAP/IPAWS attributes. Pick the values to accept; alerts with any other value are filtered out.
- **Filter content containing** - Only alerts whose title or description contains this text trigger a takeover. For example, **tornado**. The match is not case-sensitive.
- **Exclude title containing** - Skip alerts whose title contains this text. For example, **test**.
- **Category**, **Code**, **Event Code** - Include or exclude alerts by category, code or event code, as comma-separated lists. Event codes use the format valueName:value, for example **SAME:TOR**. These lists are case-sensitive.

|  |
| --- |
| **IMPORTANT** |
| A common issue is screens showing **No Content Available** after an alert is pushed, because the **Location (Screen Tags)** setting under **Advanced** maps to the alert's areaDesc value and no screen tag matches it. If you don't use screen tags to match locations, change **Location (Screen Tags)** to another value, such as **areaDesc1**. |

### Theme Settings

Click **Theme Settings** to change how the alert looks on screen.

![Theme Settings expanded, showing background image, theme, font, alignment and row options](https://support.optisigns.com/hc/article_attachments/58340284616723)

- **Background Image** - **None**, or **Custom** to pick a background. With **Custom**, a **Choose Photo** field appears; click **Choose** to pick an image that is already an asset in OptiSigns.
- **Theme** - The color theme of the alert, such as **Light Theme**.
- **Text Font** - The font of the alert text.
- **Font Size** - **Default**, or your own size.
- **Text Alignment** and **Text Position** - Where the alert text sits on the screen.
- **Max Number of Rows** - The most rows of alert text to show.

![Background Image set to Custom, showing the Choose Photo field](https://support.optisigns.com/hc/article_attachments/58340305849107)

### Alert Tone

Click **Alert Tone**, then turn on **Play a tone with alerts** to have your screens sound a tone while an alert is showing. The tone is off until you turn it on, including on CAP Alert apps you created before this option existed.

![Alert Tone turned on, showing Default tone, Play for, Repeat and Enable tone rules](https://support.optisigns.com/hc/article_attachments/58340284623763)

- **Default tone** - The tone that plays with alerts. Click the play button beside it to hear it.
- **Alert (Hi/Lo)**
- **Evacuate (Slow whoop)**
- **Fire (Electronic horn)**
- **Fire (Rapid whoop)**
- **Hazard (Yelp)**
- **Take shelter (Wail)**
- **Test (Bell)**
- **Resolved (Chime)**
- **No sound**
- **Play for** - How long the tone plays each time: **30 seconds**, **1 minute**, **2 minutes**, **5 minutes**, or **Custom…**.
- **Repeat** - Whether the tone plays again while the alert is showing: **Off**, every 5, 10, 15 or 30 minutes, **Continuously until cleared** (plays again after a short pause until the alert ends), or **Custom…**.
- **Enable tone rules** - Play a different tone for some alerts.

There is no volume setting. Screens play the tone at their current volume.

|  |
| --- |
| **NOTE** |
| Alert tones play on Android, Windows, macOS and Linux players, and only on a screen the alert takes over. A plain web link to the alert opened in a browser does not ring. |

Turn on **Enable tone rules** to pick a different tone for some alerts. For each rule, choose a field in **When**, enter the values in **Matches** (comma-separated), then choose the tone to **Play** and its own **Play for** and **Repeat**. **When** can be **Severity**, **Urgency**, **Certainty**, **Category**, **Event contains**, **SAME event code** or **WEA handling**.

For example, this rule plays **Take shelter (Wail)** for alerts with an **Extreme** severity, while every other alert plays the default tone:

![Tone rule 1 set to play Take shelter (Wail) when Severity matches Extreme](https://support.optisigns.com/hc/article_attachments/58340305853075)

Click **Add rule** to add more rules, and use the arrows beside a rule to change its order. The first rule that matches wins; an alert that matches no rule plays the default tone.

While a tone plays, background music on the screen pauses. It resumes when the alert ends, is cancelled, or is cleared by an All Clear message. A Cancel or All Clear message plays a short **Resolved** chime.

### Advanced Settings

Click **Advanced** for lifecycle handling and the tags the app reads from each message.

![Advanced expanded, showing lifecycle handling, item duration, title, description and location tags](https://support.optisigns.com/hc/article_attachments/58340284625555)

- **Enable Lifecycle Handling** - Handles Update, Cancel and All Clear messages that refer to an earlier alert, matched by its identifier. Applies only when **Content Type** is **Post to Webhook**. Turning it on shows three options:
- **Handle All Clear** - An All Clear message ends the alert and shows an All Clear notice.
- **Handle Update** - An Update message replaces the alert it refers to.
- **Handle Cancel** - A Cancel message removes the alert it refers to, and normal content resumes.
- **Item Duration (seconds)** - How long each alert item shows before the next one.
- **Title tag** - The CAP tag used as the alert title. The default is headline.
- **Description tag** - The CAP tag used as the alert text. The default is description.
- **Location (Screen Tags)** - The CAP tag matched against your screen tags to pick target screens. The default is areaDesc.

![Enable Lifecycle Handling turned on, showing Handle All Clear, Handle Update and Handle Cancel](https://support.optisigns.com/hc/article_attachments/58340284626579)

OptiSigns handles an All Clear message this way. It looks for AllClear in the message's responseType, for example `<responseType>AllClear</responseType>`. It then shows the All Clear notice until the message's expires time, for example `<expires>2027-01-31T11:23:46-05:00</expires>`. If the message has no expires time, the notice shows for 60 seconds.

When you are finished, click **Save**. The **Webhook** field now shows your webhook URL. Give that URL to your emergency alert system so it can trigger the app.

---

## Test Your CAP Alert

There are two ways to test: **Send test alert** in the app, or posting your own CAP message to the webhook.

### Send a Test Alert

Open your saved CAP Alert app with **Post to Webhook** as the **Content Type**. It works right after the first **Save**. Click **Send test alert**, then click **Send** to confirm.

Your target screens show a test alert for 30 seconds, then go back to their content. If **Play a tone with alerts** is on, they also play the test tone. While one test alert is showing, a second one is refused.

Test and exercise alerts, whether from **Send test alert** or from your alert system, show a full-width banner across the top of the screen so viewers know it isn't a real emergency. Line breaks in an alert's description are kept on screen.

### Check Alerts on the Screens Page

On the **Screens** page, a screen showing a CAP alert has a **CAP Alert** badge. While its alert tone is ringing, the screen also shows an **Alert sound playing** pill.

### Test with Postman

To test your full integration with your own CAP message, post it to the webhook with a tool such as [Postman](https://www.postman.com/).

Download or sign in to Postman, then go to **Home**, find **Send an API request**, and click **New Request**:

![Postman home with arrows pointing to the Home tab and the New Request button](https://support.optisigns.com/hc/article_attachments/33695686427411)

Change the request type to **POST**:

![Postman request type menu with POST selected](https://support.optisigns.com/hc/article_attachments/33695686435475)

Paste your CAP Alert app's webhook URL into the request URL field.

Go to the **Body** tab. You can send the data as **x-www-form-urlencoded** or as **raw** XML. Raw XML is the most common format from emergency alert services. CAP/IPAWS alerts follow the [Common Alerting Protocol Version 1.2](https://docs.oasis-open.org/emergency/cap/v1.2/CAP-v1.2-os.html) and are usually saved as .xml or .txt files. Click **raw**, open the format menu, and select **XML**:

![Postman Body tab with raw selected and XML chosen in the format menu](https://support.optisigns.com/hc/article_attachments/33695686448403)

Then paste this test message into the body:

```auto
<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<alert xmlns="urn:oasis:names:tc:emergency:cap:1.2">
    <identifier>ALERTUS_2317_67_20230131_162046</identifier>
    <sender>Tester</sender>
    <sent>2023-01-31T11:20:47-05:00</sent>
    <status>Actual</status>
    <msgType>Alert</msgType>
    <source>Alertus eEAS Server</source>
    <scope>Public</scope>
    <addresses>ALL</addresses>
    <code>IPAWSv1.0</code>
    <info>
        <language>en-US</language>
        <category>Safety</category>
        <event>TEST Event Name Override</event>
        <responseType>None</responseType>
        <urgency>Immediate</urgency>
        <severity>Severe</severity>
        <certainty>Observed</certainty>
        <eventCode>
            <valueName>SAME</valueName>
            <value>LAE</value>
        </eventCode>
        <effective>2023-01-31T11:20:47-05:00</effective>
        <onset>2023-01-31T11:20:47-05:00</onset>
        <expires>2023-01-31T11:23:46-05:00</expires>
        <headline>Test286</headline>
        <description>This is a Test of the Alertus Emergency Notification System. NO ACTION is Needed. In a real emergency, this system will be used to provide emergency information and protective actions. Please return to your normal activities.</description>
        <area>
            <areaDesc1>Tag1</areaDesc1>
            <geocode>
                <valueName>SAME</valueName>
                <value>000000</value>
            </geocode>
        </area>
        <parameter>
            <valueName>duration</valueName>
            <value>30</value>
        </parameter>
    </info>
</alert>
```

It will look like this:

![Postman POST request with the test CAP XML in the raw body](https://support.optisigns.com/hc/article_attachments/33695707719699)

The duration parameter in the message sets how long this alert stays on screen, in seconds.

Click **Send**. If the request works, the response shows **200 OK** and "status": "success":

![Postman response showing 200 OK and status success, with the Send button marked](https://support.optisigns.com/hc/article_attachments/33695707725715)

With the app's default settings, this message appears on your screen:

![Test CAP alert on a screen showing the Test286 headline and description](https://support.optisigns.com/hc/article_attachments/33695707733779)

To send the message as **x-www-form-urlencoded** instead, add a **data** key with the XML as its value, and a **duration** key with the number of seconds. The rest of the test is the same.

![Postman Body tab set to x-www-form-urlencoded with data and duration keys](https://support.optisigns.com/hc/article_attachments/33696696479251)

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the CAP Alert app, and how to solve them.

#### Screens Show "No Content Available" After an Alert

**Location (Screen Tags)** under **Advanced** maps to the alert's areaDesc value. If no screen tag matches it, no screen is targeted. If you don't use screen tags for locations, change **Location (Screen Tags)** to another value, such as **areaDesc1**.

#### Alerts Don't Appear on Screens

Check that **Status** is **Active**. An Inactive app ignores incoming alerts, and the form shows a warning while it is Inactive. Then check your **Event Filters**: an alert whose severity, certainty, urgency, text or codes don't match is filtered out.

#### "Please Enter Valid XML Data."

The **XML** box only accepts a well-formed CAP message. Check for a missing closing tag or stray characters, or paste the message into an XML validator first.

#### Send Test Alert Doesn't Work

**Send test alert** works only on a saved CAP Alert app with **Post to Webhook** as its **Content Type**. If a test alert is already showing, wait for it to finish (30 seconds) before sending another.

#### No Alert Tone Plays

Make sure **Play a tone with alerts** is on and saved, and that the screen's volume is up: the tone plays at the screen's current volume. Tones play on Android, Windows, macOS and Linux players only, and only on a screen the alert takes over. Also check that **Default tone**, or the tone of a matching rule, isn't **No sound**.

#### Can I Set the Alert Tone Volume?

No. There is no volume setting in the app; screens play the tone at their current volume.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the CAP Alert app.

---

## Related Articles

- [How to Use the Emergency Feed App](https://support.optisigns.com/hc/en-us/articles/4409673381011?ref=related)
- [How to Use the Emergency Message/Alert App](https://support.optisigns.com/hc/en-us/articles/360052513253?ref=related)
- [How to Use the Flash Message App](https://support.optisigns.com/hc/en-us/articles/360052827713?ref=related)
- [How to Use the Weather Alert App](https://support.optisigns.com/hc/en-us/articles/6757989639827?ref=related)
