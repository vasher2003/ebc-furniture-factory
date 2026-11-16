from factory.items import Part, Product
from factory.stations import Storage, Machine, Assembler, ProcessStation
from factory.furnitures_factory import Factory


if __name__ == "__main__":
    wood = Storage("Input storage", [Part.WOOD] * 30)
    legs = Storage("Legs storage")
    seats = Storage("Seats storage")
    tops = Storage("Tops storage")
    stools = Storage("Stool storage")
    drawers = Storage("Drawer storage")
    bottom_panels = Storage("Bottom panel storage")
    side_panels = Storage("Side panel storage")
    bed_site_tables = Storage("Bedsidetable storage")
    painted = Storage("Painted storage")
    output = Storage("Output storage")

    factory = Factory("Furniture factory", [
        wood, legs, seats, tops, stools, drawers, bottom_panels, side_panels, bed_site_tables, painted, output,
        Machine("Lathe", wood, legs, Part.LEG),
        Machine("Seat CNC", wood, seats, Part.SEAT),
        Machine("Top CNC", wood, tops, Part.TOP),
        Machine("Bottom panel CNC", wood, bottom_panels, Part.BOTTOM_PANEL),
        Machine("Side panel CNC", wood, side_panels, Part.SIDE_PANEL),
        Assembler("Drawer assembler", Part.DRAWER,
                  {Part.BOTTOM_PANEL: bottom_panels, Part.SIDE_PANEL: side_panels}, drawers),
        Assembler("Bedsidetable assembler", Product.BEDSIDE_TABLE,
                  {Part.LEG: legs, Part.TOP: tops, Part.DRAWER: drawers}, bed_site_tables),
        Assembler("Stool assembler", Product.STOOL,
                  {Part.LEG: legs, Part.SEAT: seats}, stools),
        ProcessStation("Painting", [stools, bed_site_tables], painted),
        ProcessStation("Quality control", [painted], output),
    ])

    img_before: str = "net_before.png"
    img_after: str = "net_after.png"

    factory.draw("net_before.png")
    print("steps:", factory.run())
    print(factory.marking())
    factory.draw("net_after.png")