# RGB LED Stick Zigbee Device

The RGB LED Stick is a small Zigbee light bar for visual notifications. Eight bright color LEDs sit in a slim 3D-printed case, a matching controller box holds the electronics, and the device joins your Zigbee network like any other smart light. Once it is paired, Home Assistant or Zigbee2MQTT can switch it on and off, set its brightness and pick one of three light effects, so an automation can catch your eye without a screen, a phone or a sound.

![Figure 1 (RGB LED Stick Zigbee Device)](./Images/Device%20-%201.jpg)

## Description

The device has two parts, joined by a short three-wire cable:

* Controller: A Seeed Studio XIAO ESP32-C6 module on a small custom circuit board, housed in a 3D-printed box. It runs the Zigbee radio and the firmware, and it is powered through its USB-C port from any 5 V USB adapter that supplies at least 0.5 A. The board adds a level shifter for a clean LED data signal and a resettable fuse.
* RGB LED Stick: A bar of eight WS2812B color LEDs, the kind used in addressable LED strips, in its own 3D-printed case. Both cases come in a desk version and a wall-mount version.

Everything needed to build the device is in this repository: the [Gerber files](./Gerbers) for the circuit board, the [print files](./Parts) for the cases, the [prebuilt firmware](./Binaries), the [Home Assistant and Zigbee2MQTT definitions](./Integrations), and the [assembly diagram and the board polarity guide](./Guides). The files are firmware version 1.0.1 and revision 1.2 of the circuit board. The design sources of the circuit board and the cases and the source code of the firmware are not included.

## Features

In your smart home software the RGB LED Stick appears as a dimmable light with an extra `Effect` selector. Three settings control it:

* State: Turns the stick on or off.
* Brightness: Sets how bright the LEDs are, from a faint glow to full power.
* Effect: Picks the pattern the stick shows while it is on. `Fade` runs a red light from one end of the stick to the other and back, leaving a fading trail. `Wipe` fills the stick with red, one LED at a time, and then with blue. `Flash` blinks the whole stick between red and blue.

The device remembers all three settings, so after a power outage it comes back exactly as it was. An indicator LED on the controller blinks until the device has joined a Zigbee network, the `Identify` function of Home Assistant and Zigbee2MQTT blinks the stick white, and a button inside the controller box pairs the device with a different network when you move it.

## Benefits

* Notifications you cannot miss: A phone notification is easy to overlook and a voice announcement is easy to miss from another room. A light bar in the corner of your eye gets noticed, and the effect tells you what kind of event it is.
* Quiet by design: The stick makes no sound, so it works next to a sleeping baby, in a bedroom at night, in a workshop too noisy for a chime, and for anyone who is hard of hearing.
* Local and private: Zigbee needs no Wi-Fi, no cloud account and no app. The device keeps working when the internet is down, and nothing about your home leaves the house.
* Easy to automate: Because it shows up as an ordinary light, every automation you already use can drive it. The only additions are a small [converter file](./Integrations/RGB_LED_Stick.mjs) for Zigbee2MQTT or a [quirk file](./Integrations/RGB_LED_Stick.py) for Home Assistant, both in this repository.
* Good for your network: The device stays plugged in and acts as a Zigbee router, relaying traffic for battery-powered sensors nearby and extending the reach of your network.
* Affordable and undemanding: It is built from a handful of common parts, a small circuit board and two 3D-printed cases, and the firmware limits the LED power to what a 0.5 A USB adapter can deliver, so a phone charger is all it needs.

## Usage

* Doorbell and visitors: Flash the stick when someone rings the bell or opens the gate. In a workshop with ear protection, or for a household member who cannot hear the bell, the light is the doorbell.
* Air and safety alerts: Show a red flash when a carbon dioxide sensor reports stale air, a gas sensor raises its alarm or a mold risk sensor warns about the basement. A calm effect at low brightness can mean "open a window", a bright flash "act now".
* Things left open or running: Turn the stick on while the garage door is still open after dark, the freezer door is ajar or a water pump has run longer than it should, and off again once the problem is gone.
* Household reminders: Let the stick tell you that the washing machine has finished, that the trash goes out tonight or that it is time for medication, without a notification on everyone's phone.
* Status at a glance: Mount one outside the home office door as a "do not disturb" light during calls, or on a shelf in the workshop to show that a long 3D print or a backup has finished.
* Children and routines: Use the fade effect as a gentle bedtime signal or as a timer visible from the play corner, with the brightness kept low.

## Getting Started

Order the circuit board with the [Gerber archive](./Gerbers/RGB_LED_Stick_Gerbers.zip), print the cases from the [print files](./Parts), solder the few components and connect the controller to the stick with the cable. Flash the [prebuilt firmware](./Binaries) to the XIAO ESP32-C6 over USB, plug the controller into a USB adapter and allow new devices to join in Zigbee2MQTT or Home Assistant. Once the indicator LED stops blinking, the stick is just another light in your automations: switch it on, set the brightness, choose the effect.

The [RGB LED Stick Zigbee Device User Manual](./RGB%20LED%20Stick.md) has the complete bill of materials with part links, step-by-step assembly instructions with photos, the firmware flashing procedure, and the setup of the Zigbee2MQTT converter and the Home Assistant quirk.

## Support

There are two support options:

* Free support: Use the [issues](https://github.com/ByteZoo-Automations/rgb-led-stick/issues) of this repository. They are answered on a best-effort basis, with no guaranteed response or resolution time (no SLA).
* Paid support: See [Support Options](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Support%20Options.md).

## Disclaimer

The RGB LED Stick is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. You build and use it at your own risk, and you are responsible for its safety and for its compliance with the laws that apply to you. The content of this repository is provided "as is", without warranty of any kind, under the [MIT License](./LICENSE.md). The prebuilt firmware contains third-party software under its own licenses, listed in [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md).

<!--- Category: Devices, Tags: Zigbee, RGB LED Stick --->