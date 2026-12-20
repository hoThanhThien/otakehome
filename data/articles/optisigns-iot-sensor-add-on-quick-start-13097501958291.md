---
title: "OptiSigns IoT Sensor Add-on - Quick Start"
slug: "optisigns-iot-sensor-add-on-quick-start-13097501958291"
article_id: "13097501958291"
source_url: "https://support.optisigns.com/hc/en-us/articles/13097501958291-OptiSigns-IoT-Sensor-Add-on-Quick-Start"
updated_at: "2026-12-15T17:20:40Z"
---

# OptiSigns IoT Sensor Add-on - Quick Start

Article URL: https://support.optisigns.com/hc/en-us/articles/13097501958291-OptiSigns-IoT-Sensor-Add-on-Quick-Start

Last updated: 2026-12-15T17:20:40Z

### In this article, we'll show you how to connect an IoT sensor to your screens and change their content when it detects something.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Set Up the Serial Connection](#SetUpTheSerialConnection)
- [Create a Lift and Learn App](#CreateALiftAndLearnApp)
- [Turn On the Sensor Add-on for a Screen](#TurnOnTheSensorAddOnForAScreen)
- [Send Commands to Other Devices](#SendCommandsToOtherDevices)
- [Troubleshooting](#Troubleshooting)

The OptiSigns IoT Sensor Add-on connects sensors that talk over a serial connection to your screens, so the content can react to what happens around them. With it, you can:

- Read sensor data about the surroundings, such as motion, temperature, humidity, or a product being lifted up or put back.
- Change what plays on the screen when the player receives a sensor event.
- Send commands to other devices, for example to turn on accent lighting or turn a monitor on or off.

In the example below, a temperature sensor sends its readings to the player. The screen shows the live temperature, and when it goes above 30°C the screen switches to an overheat alert.

![Two signage screens: a safety notice with the live sensor temperature, and a red Equipment Overheated alert](https://support.optisigns.com/hc/article_attachments/58344227141523)

This video shows the same setup for a lift-and-learn display with a Nexmosphere sensor.

---

## What You'll Need

- An OptiSigns **Engage** plan or higher. See [OptiSigns Pricing](https://www.optisigns.com/pricing).
- Admin rights on the account, to set up External Communications.
- A player with a USB port that runs on Windows, Linux, macOS, BrightSign, an OptiSigns Android Stick, or an Android device running the OptiSigns Android app installed from our website (not Google Play or Fire TV). See [How to Install OptiSigns as an APK File on Android Devices](https://support.optisigns.com/hc/en-us/articles/1500011891542). On non-OptiSigns Android devices, you'll need to approve a USB permission prompt on the screen.
- An IoT sensor or controller that communicates over a serial connection, for example an Arduino board or a Nexmosphere controller, and its documentation. On Android, the sensor must connect over USB through a common USB serial chip: FTDI, Prolific PL2303, Silicon Labs CP210x, CH340/CH341, or a USB CDC device such as an Arduino.

---

## How It Works

The setup has three parts:

- A **serial connection** tells the player how to talk to the sensor: the port it is plugged into and its communication settings.
- A **Lift and Learn** app holds your rules: when the sensor sends a certain message, play this content.
- The **Sensor Add-on** on the screen links the two, so that screen's player listens to the sensor and follows the rules.

---

## Set Up the Serial Connection

Go to **External Communications (RS232)**. In your account settings it is under **Advanced** in the left menu, or you can open it directly at [app.optisigns.com/app/s/external-coms](https://app.optisigns.com/app/s/external-coms). On the **Connections** tab, click **Add New**.

![External Communications (RS232) page on the Connections tab with Add New highlighted](https://support.optisigns.com/hc/article_attachments/58344214589203)

The **Add Connection** window opens.

![Add Connection window with Name, COM port, Baud rate, Data bits, Stop bits, Parity, Flow Controls and encoding fields](https://support.optisigns.com/hc/article_attachments/58344227149331)

|  |
| --- |
| **NOTE** |
| The right settings depend on your sensor. Check its documentation. |

Most sensors only need these three fields:

- **Name** - Any name that helps you recognize the sensor.
- **COM port** - The serial port the sensor is plugged into. Each system names its ports differently:
- **Windows** - Usually "COM" and a number, such as "COM3".
- **Linux** - Usually something like "/dev/ttyUSB0" or "/dev/ttyACM0".
- **BrightSign** - Usually "1" or "2".
- **Android** (an OptiSigns Android Stick or another Android device) - Usually "USB0". The Android app uses the first USB serial adapter it finds. If that adapter has more than one port, enter the port's number instead: "0" for the first, "1" for the second, and so on.
- **Baud rate** - The speed the sensor communicates at, from its documentation. The default is 9600, which is what the Arduino board in our example uses. Nexmosphere controllers always use 115200.

Leave **Data bits**, **Stop bits**, **Parity**, **Flow Controls**, **Receive Line Ending (EOL)** and **Receive Encoding** at their defaults unless your sensor's documentation says otherwise. On Android, **Flow Controls** has no effect. Click **Save**.

To find the COM port, open the OptiSigns side menu on the player, select **Trigger Event Viewer** and click **Show** next to **Available Serial Ports**. The viewer lists the port the sensor is on.

![The player's Trigger Event Viewer showing Sensor port: COM3 - not open under Available Serial Ports](https://support.optisigns.com/hc/article_attachments/58344227150483)

---

## Create a Lift and Learn App

Your sensor rules live in a **Lift and Learn** app. Go to **Engage** and click **New App**.

![Engage page with the New App button highlighted in the left sidebar](https://support.optisigns.com/hc/article_attachments/58344214598931)

Select **Lift and Learn** in the list on the left, then click **Build**.

![Engage new app window with Lift and Learn selected and the Build button highlighted](https://support.optisigns.com/hc/article_attachments/58344214599443)

The build form opens.

![Lift and Learn build form with Name, Change content, Play for at least, Rest for and the Play rules table](https://support.optisigns.com/hc/article_attachments/58344214601875)

- **Name** - A name for this app, shown in your assets lists.
- **Change content** - How quickly the screen switches when a rule fires: **Immediately**, or after a **Delay** in milliseconds.
- **Play for at least** - When a rule fires, its content plays for at least this many seconds. The default of 3 seconds keeps the screen from flickering when the sensor fires often.
- **Rest for** - When no rule is firing, the screen goes back to its regular content for at least this many seconds. The default is 3 seconds.

### Play Rules

Each row of **Play rules** says what to play when the sensor sends a certain message. Click **Add Rule** to add more rows; there is no limit.

- **Effective Time** - The hours and days the rule is active: **every day**, **every weekday**, weekends, or a **Custom** schedule.
- **If Detected** - The sensor message that fires the rule.
- **Tag picked up** - A product is lifted off the sensor. Fills in the Nexmosphere message XR[PU001].
- **Tag placed back** - A product is put back on the sensor. Fills in the Nexmosphere message XR[PB001].
- **Full command** - Type the sensor's whole message yourself.
- **Play Content** - What happens when the rule fires: play an **Asset** or a **Playlist**, or **Stop Playing**.
- **Commands** - Commands to send to other devices when the rule fires. Most sensor setups don't need this. See [Send Commands to Other Devices](#SendCommandsToOtherDevices).
- **Action** - Move the rule up or down in the list, or remove it.

![Play rules row with the If Detected list open showing Tag picked up, Tag placed back and Full command](https://support.optisigns.com/hc/article_attachments/58344214603283)

For a sensor that sends values rather than fixed messages, click the **<>** button next to **If Detected**. It opens a **JavaScript** editor where you can process the incoming data, for example to pull the temperature out of the Arduino's message and fire the rule above 30°C. Click **Update** to keep your code.

![JavaScript editor with the default process(value) function and Close and Update buttons](https://support.optisigns.com/hc/article_attachments/58344227155603)

### Find Your Sensor's Messages

We strongly recommend copying the exact message your sensor sends into **If Detected**. On the player, open the OptiSigns side menu and select **Trigger Event Viewer**.

![The player's side menu with Trigger Event Viewer circled](https://support.optisigns.com/hc/article_attachments/58344227157011)

When the sensor is connected, the viewer shows its COM port. Trigger the sensor, for example by lifting a product, and its message appears under **Live events**. Choose **Full command** in **If Detected** and type the message exactly as shown. It is case-sensitive. This is the easiest way to get the messages of sensors other than Nexmosphere; your sensor's manufacturer may also list them.

### Assign the App to Screens

When your rules are ready, click **Assign**. This saves the app. Under **Screen Configuration**, set **Target** to **Screens** or **Tags**, pick the screens or tags whose players have the sensor connected, and click **Push**.

![Assign step with Screen Configuration, Target set to Screens and a screen picker](https://support.optisigns.com/hc/article_attachments/58344214609683)

---

## Turn On the Sensor Add-on for a Screen

Last, tell the screen which sensor connection and app to use. Go to **Screens** and click **Edit** on the screen the sensor is connected to. Make sure its regular content is set: this is what plays when no rule is firing. In our example it is the safety notice that shows the live temperature. Then click **Advanced**.

![Edit Screen window with the Advanced section highlighted](https://support.optisigns.com/hc/article_attachments/58344227159059)

Click **More**. Next to **Sensor Add-on**, click **Activate**.

![Edit Screen more settings with the Activate button next to Sensor Add-on highlighted](https://support.optisigns.com/hc/article_attachments/58344214612371)

More settings appear:

- **Sensor Add-on** - The Lift and Learn app to use. Click **Change** to pick another one.
- **COM Connection** - The serial connection you created in the first part.
- **COM Command Template** - A set of commands to send to other devices. Leave it empty if you only read from the sensor.

|  |
| --- |
| **NOTE** |
| If **Sensor Add-on** isn't listed, this screen's player doesn't support it. On Android, that usually means the screen runs the Google Play or Fire TV version of the OptiSigns app. See [Troubleshooting](#Troubleshooting). |

Click **Save**. Now connect the sensor to the player and you are ready to go. In our example, the screen shows the temperature in real time and switches to the overheat alert when it goes above 30°C.

On an Android device that isn't an OptiSigns Android Stick, the first time the player connects to the sensor, Android asks whether to allow the OptiSigns app to access the USB device. Select **OK** with the remote, mouse or touchscreen. The player can't read the sensor until you allow it.

|  |
| --- |
| **NOTE** |
| **External COM**, just below **Sensor Add-on**, is for sending commands out to another device over a second serial connection. Leave it unchecked unless you need it. |

---

## Send Commands to Other Devices

A rule can also send a command to another device, such as a light or a speaker, when it fires. Regular sensor setups don't need this.

Go to **External Communications (RS232)**, open the **Commands** tab and click **Add New**.

![External Communications (RS232) page on the Commands tab with the tab highlighted](https://support.optisigns.com/hc/article_attachments/58344214613011)

![Add Command window with Name, Encoding, Value and Line Ending (EOL) fields](https://support.optisigns.com/hc/article_attachments/58344214614163)

- **Name** - The name you pick the command by later.
- **Encoding** - How the value is sent: **ascii** or **hex**.
- **Value** - The command itself, from the device's documentation.
- **Line Ending (EOL)** - What is sent after the value: **None**, **CR**, **LF** or **CR+LF**. The default is **CR+LF**.

Click **Save**. Then open your Lift and Learn app in **Engage**, and in the rule's **Commands** column, choose the command from the list.

![Play rules row with the Commands list open below Select commands](https://support.optisigns.com/hc/article_attachments/58344214615443)

When that rule fires, the player sends the command to the device.

---

## Troubleshooting

If the screen doesn't react to the sensor, check these first.

- **Sensor Add-on isn't in the screen's settings** - The screen's player doesn't support the add-on. On an Android device, install the OptiSigns app from our website instead of Google Play or the Amazon Appstore, and pair the screen with it. See [How to Install OptiSigns as an APK File on Android Devices](https://support.optisigns.com/hc/en-us/articles/1500011891542).
- **The Trigger Event Viewer shows the sensor port as "not open"** - The player can't open the sensor. Check the cable, and that the COM port and baud rate match your sensor's documentation. On Android, also check that the sensor uses one of the supported USB serial chips listed under What You'll Need.
- **The USB permission prompt was declined or closed** - Restart the OptiSigns app on the player, then select **OK** when Android asks again. Android may also ask again after the device restarts or the sensor is plugged back in.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the IoT Sensor Add-on.

---

## Related Articles

- [Event logging and analytics for External Communication(RS-232)](https://support.optisigns.com/hc/en-us/articles/17342932920211?ref=related)
- [AI Camera App - Quick Start](https://support.optisigns.com/hc/en-us/articles/27690296225555?ref=related)
- [Audience Intelligence (AI Camera) FAQs](https://support.optisigns.com/hc/en-us/articles/360058259834?ref=related)
- [How to use the QR Scan-to-Interact (Touchless QR) app](https://support.optisigns.com/hc/en-us/articles/8899727608083?ref=related)
- [How to use Kiosk Lite (formerly known as Interactive Kiosk app)](https://support.optisigns.com/hc/en-us/articles/360053993934?ref=related)
