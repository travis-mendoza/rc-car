"""Generate the RC car wiring diagram with Schemdraw.

This is a practical connection diagram for the differential-drive prototype,
not a PCB schematic. It emphasizes pin names, shared grounds, and power flow.
"""

from pathlib import Path

import schemdraw
import schemdraw.elements as elm
from schemdraw.elements.intcircuits import Ic, IcPin


OUTPUT_PATH = Path(__file__).with_name("rc-car-circuit.svg")


def pin(name: str, side: str, slot: str, anchorname: str) -> IcPin:
    """Use compact pin labels so adjacent wires have room to breathe."""
    return IcPin(name=name, side=side, slot=slot, anchorname=anchorname, lblsize=8)


def add_module(
    drawing: schemdraw.Drawing,
    *,
    at: tuple[float, float],
    size: tuple[float, float],
    title: str,
    pins: list[IcPin],
) -> Ic:
    """Add a labeled module block with named pin anchors."""
    module = Ic(size=size, pins=pins, lsize=8).at(at).label(title, loc="center", fontsize=10)
    drawing += module
    return module


def add_wire(
    drawing: schemdraw.Drawing,
    start: tuple[float, float],
    end: tuple[float, float],
    *,
    shape: str = "-",
    label: str | None = None,
    label_at: tuple[float, float] | None = None,
) -> None:
    drawing += elm.Wire(shape).at(start).to(end)
    if label:
        label_xy = label_at or ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
        drawing += elm.Label(label).at(label_xy)


def build_diagram(drawing: schemdraw.Drawing) -> None:
    drawing += elm.Label("RC Car Electrical Wiring Diagram").at((1.2, 6.5)).label(
        "2S LiPo differential-drive prototype", loc="bottom", fontsize=8
    )

    battery = add_module(
        drawing,
        at=(-8.5, 2.7),
        size=(2.4, 2.0),
        title="2S LiPo\n7.4V nom\n8.4V max",
        pins=[
            pin("+", "R", "1/3", "bat_pos"),
            pin("-", "R", "2/3", "bat_neg"),
            pin("BAL", "B", "1/1", "balance"),
        ],
    )

    l298n = add_module(
        drawing,
        at=(-2.6, 0.8),
        size=(3.0, 4.8),
        title="L298N\nDual H-Bridge",
        pins=[
            pin("12V", "L", "1/4", "vin"),
            pin("5V OUT", "R", "1/8", "five_v"),
            pin("IN1", "R", "3/8", "in1"),
            pin("IN2", "R", "4/8", "in2"),
            pin("ENA", "R", "5/8", "ena"),
            pin("IN3", "R", "6/8", "in3"),
            pin("IN4", "R", "7/8", "in4"),
            pin("ENB", "R", "8/8", "enb"),
            pin("GND", "B", "1/1", "gnd"),
            pin("OUT1", "T", "1/4", "out1"),
            pin("OUT2", "T", "2/4", "out2"),
            pin("OUT3", "T", "3/4", "out3"),
            pin("OUT4", "T", "4/4", "out4"),
        ],
    )

    nano = add_module(
        drawing,
        at=(3.5, 0.8),
        size=(3.0, 4.8),
        title="Arduino Nano\n5V logic",
        pins=[
            pin("5V", "L", "1/8", "five_v"),
            pin("D3", "L", "3/8", "d3"),
            pin("D4", "L", "4/8", "d4"),
            pin("D5 PWM", "L", "5/8", "d5"),
            pin("D6", "L", "6/8", "d6"),
            pin("D7", "L", "7/8", "d7"),
            pin("D9 PWM", "L", "8/8", "d9"),
            pin("GND", "B", "1/1", "gnd"),
            pin("D0 RX", "R", "6/8", "d0"),
            pin("D1 TX", "R", "8/8", "d1"),
        ],
    )

    bluetooth = add_module(
        drawing,
        at=(9.0, -0.4),
        size=(2.4, 2.7),
        title="HC-05/HC-06\nBluetooth",
        pins=[
            pin("VCC", "L", "1/4", "vcc"),
            pin("TX", "L", "2/4", "tx"),
            pin("RX", "L", "3/4", "rx"),
            pin("GND", "L", "4/4", "gnd"),
        ],
    )

    left_motor = add_module(
        drawing,
        at=(-3.7, 5.35),
        size=(2.3, 1.1),
        title="Left TT Motor\nMotor A",
        pins=[
            pin("M+", "B", "1/2", "plus"),
            pin("M-", "B", "2/2", "minus"),
        ],
    )
    right_motor = add_module(
        drawing,
        at=(-0.2, 5.35),
        size=(2.3, 1.1),
        title="Right TT Motor\nMotor B",
        pins=[
            pin("M+", "B", "1/2", "plus"),
            pin("M-", "B", "2/2", "minus"),
        ],
    )
    alarm = add_module(
        drawing,
        at=(-8.5, -0.9),
        size=(2.4, 0.9),
        title="LiPo low-voltage\nbuzzer alarm",
        pins=[pin("2S BAL", "T", "1/1", "balance")],
    )

    fuse_start = (-5.5, 3.45)
    switch_start = (-4.1, 3.45)
    add_wire(drawing, battery.bat_pos, fuse_start)
    drawing += elm.Label("XT60 +").at((-5.95, 3.7))
    drawing += elm.FuseUS().right().at(fuse_start).length(1.0).label("Inline fuse")
    drawing += elm.Switch().right().at(switch_start).length(1.0).label("Master switch")
    add_wire(drawing, (-3.1, 3.45), l298n.vin, shape="-|")
    drawing += elm.Label("+7.4V raw to L298N 12V").at((-3.35, 3.85))

    ground_y = -4.0
    add_wire(drawing, battery.bat_neg, (-7.3, ground_y), shape="-|")
    add_wire(drawing, (-7.3, ground_y), (9.2, ground_y))
    drawing += elm.Dot().at((-7.3, ground_y))
    drawing += elm.Ground().at((-7.3, ground_y))
    drawing += elm.Label("Common ground bus").at((-6.1, -3.65))
    add_wire(drawing, l298n.gnd, (-1.1, ground_y), shape="|-")
    add_wire(drawing, nano.gnd, (5.0, ground_y), shape="|-")
    add_wire(drawing, bluetooth.gnd, (8.4, ground_y), shape="-|")

    add_wire(drawing, battery.balance, alarm.balance, shape="|-")
    drawing += elm.Label("Balance connector only").at((-8.6, 0.1))

    add_wire(drawing, l298n.five_v, nano.five_v)
    drawing += elm.Label("5V regulated").at((2.1, 3.9))
    add_wire(drawing, nano.five_v, bluetooth.vcc, shape="-|")
    drawing += elm.Label("5V to BT VCC").at((7.55, 3.65))

    add_wire(drawing, l298n.out1, left_motor.plus, shape="|-")
    add_wire(drawing, l298n.out2, left_motor.minus, shape="|-")
    add_wire(drawing, l298n.out3, right_motor.plus, shape="|-")
    add_wire(drawing, l298n.out4, right_motor.minus, shape="|-")

    add_wire(drawing, l298n.in1, nano.d3)
    add_wire(drawing, l298n.in2, nano.d4)
    add_wire(drawing, l298n.ena, nano.d5)
    add_wire(drawing, l298n.in3, nano.d6)
    add_wire(drawing, l298n.in4, nano.d7)
    add_wire(drawing, l298n.enb, nano.d9)

    add_wire(drawing, nano.d0, bluetooth.tx)

    divider_start = (7.15, -2.55)
    divider_node = (8.25, -2.55)
    add_wire(drawing, nano.d1, divider_start, shape="-|")
    drawing += elm.Resistor().right().at(divider_start).length(1.1).label("10k")
    add_wire(drawing, divider_node, bluetooth.rx, shape="-|")
    drawing += elm.Dot().at(divider_node)
    drawing += elm.Resistor().down().at(divider_node).length(0.9).label("20k")
    add_wire(drawing, (8.25, -3.45), (8.25, ground_y))
    drawing += elm.Label("Nano TX divider\n~3.3V at HC RX").at((9.0, -2.85))

    drawing += elm.Label(
        "Control lines: D3->IN1, D4->IN2, D5 PWM->ENA, D6->IN3, D7->IN4, D9 PWM->ENB"
    ).at((1.2, -5.05))
    drawing += elm.Label(
        "Note: install the L298N 5V-EN jumper when using its onboard 5V regulator to power the Nano."
    ).at((1.2, -5.45))
    drawing += elm.Label(
        "All GND connections share the same physical common ground node."
    ).at((1.2, -5.85))


def render(
    output_path: Path,
    *,
    canvas: str = "svg",
    dpi: float = 72,
) -> None:
    schemdraw.config(unit=1.0, fontsize=8)
    with schemdraw.Drawing(
        file=str(output_path), show=False, canvas=canvas, dpi=dpi
    ) as drawing:
        build_diagram(drawing)
    print(f"Wrote {output_path}")


def main() -> None:
    render(OUTPUT_PATH)


if __name__ == "__main__":
    main()
