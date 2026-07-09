# Vehicle Electrical Specification

## Component 1: Arduino Nano
- VCC/5V: Receives 5V regulated input from L298N
- GND: Common ground reference
- D3: Digital Output -> L298N IN1 (Motor A Direction 1)
- D4: Digital Output -> L298N IN2 (Motor A Direction 2)
- D5: PWM Output    -> L298N ENA (Motor A Speed)
- D6: Digital Output -> L298N IN3 (Motor B Direction 1)
- D7: Digital Output -> L298N IN4 (Motor B Direction 2)
- D9: PWM Output    -> L298N ENB (Motor B Speed)
- D0 (RX): Receive   <- HC-05 TX (Direct connection)
- D1 (TX): Transmit  -> 10k Resistor -> HC-05 RX (Voltage Divider Node)

## Component 2: L298N Motor Driver Module
- 12V Screw Terminal: Accepts +7.4V raw power from 2S LiPo Battery after the inline fuse and master power switch
- GND Screw Terminal: Connects to Battery (-) and Arduino Nano GND
- 5V Screw Terminal: Output -> Powers Arduino Nano 5V Pin (Jumper engaged)
- IN1, IN2, ENA: Connected to Nano D3, D4, D5 respectively
- IN3, IN4, ENB: Connected to Nano D6, D7, D9 respectively
- OUT1 / OUT2 Terminal Block: Left TT Motor (Motor A)
- OUT3 / OUT4 Terminal Block: Right TT Motor (Motor B)

## Component 3: HC-05 Bluetooth Module
- VCC: Connected to Arduino Nano 5V
- GND: Connected to Common GND
- TX: Connected directly to Nano RX (D0)
- RX: Connected to the center node of the 10k/20k Ohm voltage divider fed by Nano TX (D1)

## Component 4: Power & Safety
- Battery: 2S 7.4V LiPo with XT60 output adapted to the power wiring
- Positive Power Path: Battery (+) -> inline fuse -> master power switch -> L298N 12V screw terminal
- Negative Power Path: Battery (-) -> common ground node -> L298N GND, Arduino Nano GND, and HC-05 GND
- Monitor: Low-Voltage Buzzer plugged directly into the LiPo 2S white balance connector