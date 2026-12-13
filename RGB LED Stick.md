# RGB LED Stick Zigbee Device User Manual

The RGB LED Stick is a Zigbee device for visual notifications. It can be turned on and off, and its LED brightness and light effect can be customized.

> [!NOTE]
> The files that this manual refers to are in the [Parts](./Parts), [Gerbers](./Gerbers), [Guides](./Guides), [Binaries](./Binaries) and [Integrations](./Integrations) folders of this repository. To download them all, select `Code` and then `Download ZIP` on the [repository page](https://github.com/ByteZoo-Automations/rgb-led-stick).

> [!WARNING]
> The RGB LED Stick is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. Build and use it at your own risk.

## Bill of Materials

The RGB LED Stick Zigbee Device consists of the following parts:

* 1x: Seeed Studio XIAO ESP32-C6
  * [Seeed Studio XIAO ESP32-C6](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C6-p-5884.html)
  * [Seeed Studio XIAO ESP32-C6 (Amazon)](https://www.amazon.com/dp/B0DJ6N55FX)
* 1x: RGB LED Stick 8 X WS2812B (Operating Voltage: 5V, Operating Current: 8 LEDs x 60mA each = 480mA, Power Draw: 2.4W)
  * [RGB LED Stick 8 X WS2812B](https://www.amazon.com/dp/B0BWH95XSH)
* 1x: JST-XH Connector (Header Through Hole, Right Angle, 3-Pin, Male)
  * [S3B-XH-A-1](https://www.digikey.com/en/products/detail/jst-sales-america-inc/S3B-XH-A-1/1556255)
* 1x: Level Shifter 74AHCT1G125 (SOT-23-5)
  * [SN74AHCT1G125DBVR](https://www.digikey.com/en/products/detail/texas-instruments/SN74AHCT1G125DBVR/376028)
* 1x: Resettable Fuse (PTC, 0.75A Hold, 1812)
  * [1812L075PR](https://www.digikey.com/en/products/detail/littelfuse-inc/1812L075PR/267853)
* 1x: Resistor (330 Ohm, 0805)
  * [RC0805FR-07330RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07330RL/727866)
* 1x: Resistor (10 kOhm, 0805)
  * [RC0805FR-0710KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535)
* 1x: Capacitor (100nF, 0805)
  * [CL21B104KBCNNNC](https://www.digikey.com/en/products/detail/samsung-electro-mechanics/CL21B104KBCNNNC/3886661)
* 1x: JST-XH Connector (Header Through Hole, 3-Pin, Male)
  * [B3B-XH-A](https://www.digikey.com/en/products/detail/jst-sales-america-inc/B3B-XH-A/1651046)
  * [JST-XH 2.5mm Connector Kit](https://www.amazon.com/dp/B0DYJF6N6F)
* 2x: JST-XH Connector (3-Pin, Female)
  * [XHP-3](https://www.digikey.com/en/products/detail/jst-sales-america-inc/XHP-3/1651017) with 6x Crimp Contact [SXH-001T-P0.6](https://www.digikey.com/en/products/detail/jst-sales-america-inc/SXH-001T-P0-6/527370) (the housings come without contacts)
  * [JST-XH 2.5mm Connector Kit](https://www.amazon.com/dp/B0DYJF6N6F)
* 1x: USB Charging Cable
  * [USB Fast Charging Cable](https://www.amazon.com/dp/B085SBKFJR)
* 1x: 26AWG Cable (3-Pin)
  * [BNTECHGO 26 Gauge Silicone Ribbon Cable 3P](https://www.amazon.com/dp/B09X47LSMN)
* 4x: Flathead Screw M2.2x10mm
  * [Flathead Screw Set](https://www.amazon.com/dp/B0CJJLM8LX)
* 4x: Flathead Screw M2.2x8mm
  * [Flathead Screw Set](https://www.amazon.com/dp/B0CJJLM8LX)
* 2x: Phillips Screw M2x4mm
  * [Phillips Screw Set](https://www.amazon.com/dp/B08ZMZ1FSR)
* 4x: 3D Printed Parts
  * [Controller_Base.3mf](./Parts/Controller_Base.3mf)
  * [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) / [Controller_Cover_Handles.3mf](./Parts/Controller_Cover_Handles.3mf) (wall mount version)
  * [Stick_Base.3mf](./Parts/Stick_Base.3mf)
  * [Stick_Cover.3mf](./Parts/Stick_Cover.3mf) / [Stick_Cover_Handles.3mf](./Parts/Stick_Cover_Handles.3mf) (wall mount version)
* 1x: Custom PCB
  * [RGB_LED_Stick_Gerbers.zip](./Gerbers/RGB_LED_Stick_Gerbers.zip)
* 8x: Silicone Pads 6mm (Optional)

Before assembling the device, make sure you have all the required parts, including the 3D-printed parts and the custom PCB.

> [!NOTE]
> The 3D-printed parts do not require any special print configuration (Print Settings: 0.20mm Balanced, Infill: 15%, Nozzle: 0.4mm, Material: PLA) except for adding supports for [Controller_Cover.3mf](./Parts/Controller_Cover.3mf), since the connector slots have overhangs. To order the custom PCB, upload [RGB_LED_Stick_Gerbers.zip](./Gerbers/RGB_LED_Stick_Gerbers.zip) to a PCB manufacturing service as described in [Order Custom PCB](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Order%20Custom%20PCB.md).

## Assembly Instructions

Here are the assembly instructions for each device component:

* Controller: Solder each component onto the `Custom PCB` according to the [RGB LED Stick Assembly.pdf](./Guides/RGB%20LED%20Stick%20Assembly.pdf) diagram. First, solder the surface-mount parts: the `Level Shifter 74AHCT1G125 (SOT-23-5)` (`U1`), the `Capacitor (100nF, 0805)` (`C1`), the `Resistor (330 Ohm, 0805)` (`R1`), the `Resistor (10 kOhm, 0805)` (`R2`), and the `Resettable Fuse (PTC, 0.75A Hold, 1812)` (`F1`). Next, solder the `Seeed Studio XIAO ESP32-C6` flat onto the `Custom PCB`, without pin headers: place it on the `ESP32-C6_1` outline with the USB-C port over the notch in the edge of the board and the antenna over the slot, tack one corner pad, check the alignment, and then solder each of the 14 castellated pads along its two long edges to the pad underneath. The pads on the underside of the `Seeed Studio XIAO ESP32-C6` are not used. Then, solder the `JST-XH Connector (Header Through Hole, Right Angle, 3-Pin, Male)` onto the `Custom PCB`. Mount the `Custom PCB` onto the [Controller_Base.3mf](./Parts/Controller_Base.3mf), cover it with the [Controller_Cover.3mf](./Parts/Controller_Cover.3mf), and secure both parts using four `Flathead Screw M2.2x10mm` screws. Attach four `Silicone Pads 6mm` to the bottom corners of the controller case.

* **Warning**: The following components require a specific orientation. Detailed instructions on how to position them on the board are provided in [RGB LED Stick Board Polarity.pdf](./Guides/RGB%20LED%20Stick%20Board%20Polarity.pdf).
  * XIAO ESP32-C6 (flat on the board, USB-C over the notch in the top edge, its D0 pad at the pad next to the silkscreen dot)
  * U1 Level Shifter (three-pin side toward R2 and the XIAO; pin 1 at the triangle, lower right, next to C1)
  * J1 JST-XH Connector (flat on the board, openings facing out over the bottom edge; pin 1 is at the triangle)
  * Cable (with both ends plugged in, pin 1 of `J1` reaches the `DI` pad of the stick)

![Figure 1.1 (Controller)](./Images/Controller%20-%201.jpg)

![Figure 1.2 (Controller)](./Images/Controller%20-%202.jpg)

* RGB LED Stick: Solder the `JST-XH Connector (Header Through Hole, 3-Pin, Male)` directly onto the `RGB LED Stick 8 X WS2812B`. Mount the stick onto the [Stick_Base.3mf](./Parts/Stick_Base.3mf) and secure it with two `Phillips Screw M2x4mm` screws. Add the [Stick_Cover.3mf](./Parts/Stick_Cover.3mf) and secure it to the base using four `Flathead Screw M2.2x8mm` screws. Attach four `Silicone Pads 6mm` to the bottom corners of the stick case.

![Figure 2.1 (RGB LED Stick)](./Images/RGB%20LED%20Stick%20-%201.jpg)

![Figure 2.2 (RGB LED Stick)](./Images/RGB%20LED%20Stick%20-%202.jpg)

* Cable: Attach a `JST-XH Connector (3-Pin, Female)` to each end of the `26AWG Cable (3-Pin)`. Crimp the wires so that, with both ends plugged in, pin 1 of the controller connector `J1` (marked with a triangle on the `Custom PCB`) reaches the `DI` pad of the stick, pin 2 reaches `+5V`, and pin 3 reaches `GND`. The three wires look identical, so check every connection with a continuity tester before powering the device: reversing one connector swaps `DI` and `GND`.

![Figure 3 (Cable)](./Images/Cable.jpg)

Once the individual components are ready, follow these instructions to assemble the complete device:

* Device: Connect the `Controller` and `RGB LED Stick` components using the `Cable`. Plug the `USB Charging Cable` into the USB-C port of the `Seeed Studio XIAO ESP32-C6` and into a 5V DC adapter (minimum 0.5A).

Make sure the following connections between the controller connector `J1` and the `RGB LED Stick 8 X WS2812B` are correct:

| Controller (J1) |             ESP32-C6 Signal            | RGB LED Stick |
|:---------------:|:--------------------------------------:|:-------------:|
|      Pin 3      |                   GND                  |      GND      |
|      Pin 2      |         VBUS (through the fuse)        |      +5V      |
|      Pin 1      | D0 (GPIO0) (through the level shifter) |       DI      |

![Figure 4.1 (Device)](./Images/Device%20-%201.jpg)

![Figure 4.2 (Device)](./Images/Device%20-%202.jpg)

![Figure 4.3 (Device)](./Images/Device%20-%203.jpg)

## Device Software

* Flash Device Software: Flash the prebuilt firmware in the [Binaries](./Binaries) folder to the `Seeed Studio XIAO ESP32-C6` with `esptool` (`pip install esptool`). Connect the XIAO to the computer with a USB-C data cable and run the following command from inside the folder (on Windows the port is a `COM` port):

```
python -m esptool --chip esp32c6 --port /dev/ttyACM0 --baud 460800 --before default-reset --after hard-reset write-flash @flash_args
```

> [!NOTE]
> If esptool cannot connect, hold the XIAO's `Boot` button (marked `B`) while plugging in the cable, then run the command again. The XIAO ESP32-C6 can be flashed before or after it is soldered to the `Custom PCB`.

* Zigbee2MQTT: Use the [RGB_LED_Stick.mjs](./Integrations/RGB_LED_Stick.mjs) external converter in Zigbee2MQTT. Copy the file into the `external_converters` folder next to the Zigbee2MQTT `configuration.yaml` (create the folder if it does not exist), restart Zigbee2MQTT, and then pair the device. Zigbee2MQTT 2.11.0 and later loads external converters only when `enable_external_js` is set to `true` in the `advanced` section of `configuration.yaml`; new installations have it disabled.

* Home Assistant (ZHA): Use the [RGB_LED_Stick.py](./Integrations/RGB_LED_Stick.py) quirk (quirks v2) in the Zigbee Home Automation integration. Copy the file into the custom quirks folder set with `custom_quirks_path` in the `zha` section of `configuration.yaml`, restart Home Assistant, and then pair the device. The quirk is not needed when the device is connected through Zigbee2MQTT.

> [!NOTE]
> The external converter is written for Zigbee2MQTT 2.2.0 or later and the quirk for Home Assistant 2026.8 or later. Connected through ZHA, the device appears in Home Assistant as a dimmable light plus an `Effect` selector (`Fade`, `Wipe`, `Flash`). Connected through Zigbee2MQTT, the effect belongs to the light itself: the light entity offers the effects `fade`, `wipe` and `flash`, and the separate `Effect` selector entity is created disabled (enable it in the entity's settings if you prefer a selector). In the Zigbee2MQTT device page the values appear as `state`, `brightness` and `effect` (`fade`, `wipe`, `flash`), next to an `identify` button.

## Device Usage

* Connect Device To Zigbee Network: After flashing the software, power on the device to start the connection process. In Zigbee2MQTT, select `Permit Join` to allow the device to connect to the Zigbee network; in Home Assistant, add a new device in the Zigbee Home Automation integration. The built-in device LED will blink until the connection completes successfully and will then turn off. If you need to reconnect the device, remove the [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) and press and hold the `Boot` button (marked `B`) on the `Seeed Studio XIAO ESP32-C6` for more than 3 seconds; this also restores the default state, brightness and effect. The `Reset` button (marked `R`) only restarts the device.

* Adjust Device Parameters (Optional): Once the device is connected to the Zigbee network, you can adjust the following parameters: `State` (on/off), `Brightness` (LED brightness [0-254]), and `Effect` (LED light effect [`Fade`, `Wipe`, `Flash`]). The device keeps the state, brightness and effect across power cycles and shows the last setting as soon as it is powered on.

* Identify: `Identify` from Zigbee2MQTT or Home Assistant blinks the RGB LED Stick white (at the set brightness) for the requested time.

> [!NOTE]
> The device is a Zigbee router: it relays traffic for other devices and should stay plugged in.

<!--- Category: Devices, Tags: Zigbee, RGB LED Stick --->